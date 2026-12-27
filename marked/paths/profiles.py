"""Size checks, actual side placements and the surviving full profiles.
The return value consists only of possible isolated ordinary edges.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from itertools import pairwise, product
from time import perf_counter as clock

from endpoints import CASES, CYCLE, level_eight, sites
from marks import base, cover_extras, nominal, profile, require, tests
from window import narrow, verify8


def states(code):
    # Reverse each path and permute equal components.
    def seq(k):
        for v in product(range(4), repeat=k):
            if v <= v[::-1]:
                yield v

    for blocks in product(*(seq(int(k)) for k in code)):
        if any(len(A) == len(B) and A > B for A, B in pairwise(blocks)):
            continue
        L = sum(blocks, ())
        ids = tuple(0 if d == 0 else 3 - d if d in (1, 2) else 3 for d in L)
        flipped = []
        k = 0
        for g in blocks:
            b = ids[k : k + len(g)]
            flipped.append(min(b, b[::-1]))
            k += len(g)
        if tuple(sorted(flipped, key=lambda v: (-len(v), v))) < blocks:
            continue
        yield (
            sum(1 << j for j, v in enumerate(L) if v & 1),
            sum(1 << j for j, v in enumerate(L) if v & 2),
        )


def placements(L, assignments):
    """The two-side test before the special treatment of ten endpoints."""
    n = len(L)
    t, cap = 10, 7
    tested = sent = 0
    easy = {}
    difficult = set()
    exact = set()

    def solve(k):
        if k not in easy:
            easy[k] = verify8(10, 8, k)[2] is None
        if not easy[k] and k not in difficult:
            difficult.add(k)
            if verify8(10, 8, k, True)[2] is not None:
                exact.add(k)
        return easy[k]

    full = (1 << n) - 1
    pp, ee, hh = tests(L)
    for x, y in assignments:
        px = pp[x]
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
            todo = [(a, kmin - a) for a in range(amin, kmin - bmin + 1)]
            seen = set()
            while todo:
                a, b = todo.pop()
                if (a, b) in seen:
                    continue
                seen.add((a, b))
                if c + a > t - 2 + px or c + b > t - 2 + py:
                    continue
                j = (c, min(a, b), max(a, b), p, r, z, E)
                tested += 1
                if nominal(t, *j, cap):
                    continue

                if cover_extras(t, c, a, b, p, r, E, cap, L, x, y):
                    continue
                if r and cover_extras(t, c, a, b, p, 0, E, cap, L, x, y):
                    continue
                sent += 1
                status = [solve(k) for k in profile(L, x, y, c, a, b, px, py)]
                require(status, "profile placements")
                if not all(status):
                    # An argument that uses both full sides applies at the
                    # current sizes only. Recompute the mark placements for
                    # bigger eligible sides from x,y, not from a smaller profile.
                    todo.extend(((a + 1, b), (a, b + 1)))

    return tested, sent, len(easy), len(difficult), exact


def run(code):
    t0 = clock()
    tested, sent, nprofiles, nfail, exact = placements(sites(code), states(code))
    final = narrow(code, sorted(exact))
    print(
        code,
        tested,
        sent,
        nprofiles,
        nfail,
        len(exact),
        len(final),
        round(clock() - t0, 1),
        flush=True,
    )
    require(len(exact) == {"433": 4, "442": 7}.get(code, 0), "full profiles")
    require(len(final) == (4 if code == "442" else 0), "final pairs")
    return final


def eight():
    rows = level_eight()
    for k in rows:
        require(verify8(8, 7, k)[2] is None, ("level eight", k))
    print("level eight passed", len(rows), flush=True)


def ten():
    print(
        "shape | size tests | detailed | profiles | unresolved | full | isolated edges | seconds",
        flush=True,
    )
    return {g: run(g) for g in (CYCLE,) + CASES}


if __name__ == "__main__":
    if not sys.argv[1:]:
        eight()
        ten()
    for s in sys.argv[1:]:
        if s == "eight":
            eight()
        else:
            run(s)
