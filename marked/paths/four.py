"""The nonstar case of three high leaves and one deletion.
See RESERVES.md. Run from any directory with Python 3.10+ and python-sat.
"""

import sys
from functools import lru_cache
from itertools import combinations as choose
from itertools import combinations_with_replacement
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "threshold"))
from leaves70 import edgecount
from links13 import cliques, require
from supply import allowed, chain, parts, residual, shape, union
from twosets import SPECIAL, core, options, standard


def placements(A, B, prior):
    # On a marked P4, its only possible extra edge joins the two tips.
    # A two-edge matching here is induced.
    for k, rows in enumerate(parts(B)):
        for Z in choose(range(len(A)), k):
            o = Z + tuple(range(len(A), len(A) + len(B) - k))
            for W in rows:
                Q = union(A, W, o)
                banned = prior + [
                    (o[i], o[j])
                    for i, j in choose(range(4), 2)
                    if W[i] & W[j] or (edgecount(W) == 2 and not (W[i] >> j & 1))
                ]
                if any(Q[i] >> j & 1 for i, j in banned):
                    continue
                P = union((0,) * len(Q), W, o)
                yield Q, P, banned


def exceptional():
    types = [chain(4), shape(4, [(0, 1), (2, 3)])]
    for A, B, H in combinations_with_replacement(types, 3):
        a, b, ban = next(placements((), A, []))
        for q, d, ban2 in placements(a, B, ban):
            for m, s, f in placements(q, H, ban2):
                if any(cliques(m, 5)):
                    continue
                if any(standard(residual(m, 1 << i)) for i in range(len(m))):
                    continue
                require(len(m) == 6, ("support", m))
                triple = (b + (0,) * (6 - len(b)), d + (0,) * (6 - len(d)), s)
                require(
                    all(sum(bool(t[i]) for t in triple) == 2 for i in range(6)),
                    ("multiplicity", m, triple),
                )
                require(
                    all(
                        sum(bool(x) and bool(y) for x, y in zip(p, r)) == 2
                        for p, r in choose(triple, 2)
                    ),
                    ("overlap", m, triple),
                )
                yield m, triple, f


def reduce_pair(B, C):
    q = tuple(u | v for u, v in zip(B, C))
    for i in range(6):
        w = residual(q, 1 << i)
        if edgecount(w) <= 3 and sum(bool(x) for x in w) <= 4:
            yield i, w


@lru_cache(None)
def usable(w):
    # The two smaller prescriptions together need not obey a chord
    # restriction. Certify even after further deletions at other leaves.
    if allowed(w):
        return True
    if any(cliques(w, 3)):
        return False
    if any(
        (edgecount(w), sum(bool(x) for x in w)) == (edgecount(t), len(t)) and core(w) == t
        for t in SPECIAL
    ):
        return False
    return all(usable(residual(w, 1 << i)) for i, h in enumerate(w) if h)


def main():
    visits = 0
    cases = list(exceptional())
    require(len(cases) == 35, "three leaves")
    for m, triple, ban in cases:
        choices = [p for x, y in choose(triple, 2) for p in reduce_pair(x, y)]
        # An empty low prescription needs only the reduced pair.
        require(choices and any(allowed(w) for i, w in choices), ("empty", m))
        for H in options(5, 6):
            for k, rows in enumerate(parts(H)):
                for Z in choose(range(6), k):
                    o = Z + tuple(range(6, 6 + len(H) - k))
                    for W in rows:
                        F = union(m, W, o)
                        if any(F[i] >> j & 1 for i, j in ban):
                            continue
                        if any(
                            F[o[i]] >> o[j] & 1 for i, j in choose(range(len(W)), 2) if W[i] & W[j]
                        ):
                            continue
                        if any(cliques(F, 5)):
                            continue
                        visits += 1
                        require(
                            any(usable(residual(union(w, W, o), 1 << j)) for j, w in choices),
                            ("four leaves", triple, W, o),
                        )
    print("triple exceptions", len(cases), "fourth placements", visits, flush=True)
    require(visits == 77651, "four leaves")


if __name__ == "__main__":
    main()
