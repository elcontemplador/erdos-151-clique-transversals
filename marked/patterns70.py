"""Shared traces for a maximal five-clique when the excess is ten.

Bit i represents anchor i. Python 3.10+ standard library.
This enumerates multisets, including repeated exterior traces.
"""

from itertools import combinations, combinations_with_replacement, permutations

ALL = 31
BITS = (1, 2, 4, 8, 16)
PAIRS = tuple(sum(t) for t in combinations(BITS, 2))
THREES = tuple(ALL ^ p for p in PAIRS)
FOURS = tuple(ALL ^ b for b in BITS)
RENAME = tuple(
    tuple(sum(q[i] for i in range(5) if a & (1 << i)) for a in range(32))
    for q in permutations(BITS)
)
EXPECTED = {
    (3, 5, 6, 9, 10, 12, 17, 18, 20, 24),
    (3, 5, 9, 14, 17, 22, 26),
    (3, 12, 21, 22, 25, 26),
    (7, 11, 21, 26, 28),
}


def canonical(L):
    return min(tuple(sorted(q[x] for x in L)) for q in RENAME)


def classify():
    out = set()
    for u in range(4):
        for t in range((10 - 3 * u) // 2 + 1):
            p = 10 - 3 * u - 2 * t
            if 2 * p + 3 * t + 4 * u < 15:
                continue
            seen = set()
            for A in combinations_with_replacement(FOURS, u):
                for B in combinations_with_replacement(THREES, t):
                    large = A + B
                    key = canonical(large)
                    if key in seen:
                        continue
                    seen.add(key)
                    # A pair without any witness of size at least three
                    # needs its own trace unless both opposite faces extend.
                    forced = tuple(
                        e
                        for e in PAIRS
                        if not any((g & e) == e for g in large)
                        and not all((ALL ^ b) in A for b in BITS if b & e)
                    )
                    if len(forced) > p:
                        continue
                    for rest in combinations_with_replacement(PAIRS, p - len(forced)):
                        L = large + forced + rest
                        if any(sum(bool(b & g) for g in L) < 3 for b in BITS):
                            continue
                        signatures = {
                            tuple(i for i, g in enumerate(L) if (g & e) == e) for e in PAIRS
                        }
                        if len(signatures) == 10:
                            out.add(canonical(L))
    return out


if __name__ == "__main__":
    result = classify()
    if result != EXPECTED:
        raise ArithmeticError(result)
    for L in sorted(result):
        print(L, [sum(bool(b & g) for g in L) for b in BITS])
    print("Four trace patterns.")
