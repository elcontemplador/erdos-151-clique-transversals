"""Small controls for the proof tools. No solver required."""

import argparse
from itertools import product
from random import Random
from census import report, require, edges, projection, size
from stars import W, X, check, kind, small_links
from charges import verify
from products import Pages, library, vector


def local():
    require(all(kind(W, i) == 2 for i in range(8)), "W singletons")
    # Two distinct patterns need not be nested.
    A = (192, 192, 176, 176, 76, 76, 51, 15)
    require(check(A, 1 << 2, 1 << 2, 1 << 7), "incomparable patterns")
    # Directly test the projected spoke assignments without truth-table masks.
    tested = 0
    for A in (*small_links(), X):
        E = edges(A)
        rows = projection(A, 3)
        for x in (0, 1, 7, 318, (1 << size(A)) - 1):
            values = set()
            for u in range(1 << len(A)):
                for j, e in enumerate(E):
                    red = (u & e).bit_count() + ((x >> j) & 1)
                    if red in (0, 3):
                        break
                else:
                    values.add(u % 8)
            require(values == {t for t, r in enumerate(rows) if (r >> x) & 1}, "projection")
            tested += 1
    report("Projection controls", tested)


def synthetic(path):
    # Four one-bit positions on each side, random blocked and live masks.
    check = library(path)
    rng = Random(1701)
    p = Pages.__new__(Pages)
    p.data = [
        None,
        (((0, 1),), ((0, 2),), ((0, 1),), ((0, 2),)),
        ((), ((0, 3),), ((0,),), ((0, 3),)),
        tuple(((0, 1, 2), (0, 3)) for _ in range(4)),
    ]
    yes = no = 0
    for k in range(16):
        order = list(range(4))
        rng.shuffle(order)
        span = tuple((i, 1, order[i], 1) for i in range(4))
        jobs = tuple(tuple(rng.randrange(4) for _ in range(4)) for _ in range(32))
        L = [rng.randrange(8) for _ in range(16)]
        R = [rng.randrange(8) for _ in range(16)]
        blocked = [rng.randrange(8) for _ in range(16)]

        def direct(job):
            for x, y in product(range(16), repeat=2):
                if not L[x] or not R[y] or R[y] & ~blocked[x]:
                    continue
                choices = []
                for i, u in enumerate(job):
                    digit = ((x >> i) & 1) + 2 * ((y >> order[i]) & 1)
                    choices.append(p.data[u][digit] if u else ((0,),))
                for families in product(*choices):
                    for edits in product(*families):
                        a = x ^ sum((d & 1) << i for i, d in enumerate(edits))
                        b = y ^ sum((d >> 1) << order[i] for i, d in enumerate(edits))
                        if R[b] & ~blocked[a]:
                            break
                    else:
                        return True
            return False

        expected = sum(int(direct(job)) << j for j, job in enumerate(jobs))
        spans, pool, cmd = p.serialize(span, jobs)
        found = check(
            4, 16, 16, spans, vector(L), vector(blocked), vector(R), pool, 32, cmd, 2**32 - 1
        )
        require(expected == found, "product control")
        yes += found.bit_count()
        no += 32 - found.bit_count()
    require(yes > 0 and no > 0, "positive and negative controls")
    report("Product controls", yes, "accepted,", no, "rejected")


def reject(data, unit, prices):
    # These are controls on the supplied certificate, not on all possible ones.
    tests = [
        (unit, {}, "vertex"),
        (unit, {k: -1 for k in prices}, "triangle"),
        (unit, {**prices, (3, 13, 3): 4}, "vertex"),
        (0, prices, "positive"),
    ]
    for m, P, expected in tests:
        try:
            verify(data, m, P)
        except ValueError as err:
            require(expected in str(err), "wrong failure")
        else:
            raise ValueError("invalid certificate accepted")
    report("Rejected alterations", len(tests))


if __name__ == "__main__":
    from verify import LIB

    parser = argparse.ArgumentParser()
    parser.add_argument("--library", type=str, default=LIB)
    args = parser.parse_args()
    local()
    synthetic(args.library)
