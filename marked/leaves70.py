"""Independent leaves and the order-70 equality case in a K4-free host.

Run python3 -I -B leaves70.py. See SEVENTY_TF.md and pairs70.py.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pairs70 import SPECIAL
from supply import chain, shape, parts, union, residual, remap, four_cycle, allowed
from links13 import bits, cliques, representative, failed, root_blocks, filter_states, require


def edgecount(a):
    return sum(t.bit_count() for t in a) // 2


def path_code(a):
    if any(x.bit_count() > 2 for x in a):
        return None
    sizes = []
    rest = sum(1 << j for j, t in enumerate(a) if t)
    while rest:
        front = rest & -rest
        group = 0
        while front:
            u = front & -front
            front ^= u
            group |= u
            front |= a[u.bit_length() - 1] & ~group
        rest ^= group
        n = group.bit_count()
        if sum(a[i].bit_count() for i in bits(group)) != 2 * (n - 1):
            return None
        sizes.append(n)
    return "".join(map(str, sorted(sizes, reverse=True)))


def works(a, sets):
    if allowed(a):
        return "basic"
    code = path_code(a)
    if code not in SPECIAL:
        return None
    # In the two ten-endpoint markings, the tips of every pair of
    # incident marks must belong to a common induced reserve.
    if sum(map(int, code)) == 10:
        for x in a:
            for j, k in combinations(bits(x), 2):
                if not any((U >> j) & (U >> k) & 1 for U in sets):
                    return None
    return code


def place(A, B, prior):
    # Choose the overlap in the old graph, order the identified
    # vertices of the new graph, then append all remaining vertices.
    for j, L in enumerate(parts(B)):
        for Z in combinations(range(len(A)), j):
            o = Z + tuple(range(len(A), len(A) + len(B) - j))
            for W in L:
                Q = union(A, W, o)
                if remap(Q, o) != W or any(
                    remap(Q, tuple(bits(U))) != remap(A, tuple(bits(U))) for U in prior
                ):
                    continue
                yield Q, sum(1 << i for i in o)


def overlays():
    types = [chain(4), shape(4, [(0, 1), (2, 3)])]
    tally = Counter()
    for A, B, C in combinations_with_replacement(types, 3):
        for Q, d in place(A, B, (15,)):
            for M, b in place(Q, C, (15, d)):
                if any(cliques(M, 4)):
                    continue
                sets = (15, d, b)
                for i in range(len(M)):
                    result = works(residual(M, 1 << i), sets)
                    if result:
                        tally[result] += 1
                        break
                else:
                    require(
                        len(M) == 6
                        and all((x & y).bit_count() == 2 for x, y in combinations(sets, 2)),
                        (M, sets),
                    )
                    tally["six vertices"] += 1
    print("overlays", sum(tally.values()), sorted(tally.items()), flush=True)
    require(sum(tally.values()) == 10370 and tally["six vertices"] == 27, "overlap counts")


def succeeds(a):
    n = len(a)
    if max(t.bit_count() for t in a) >= 7:
        return True
    hi = sum(1 << j for j, t in enumerate(a) if t.bit_count() >= 3)
    top = sum(1 << j for j, t in enumerate(a) if t.bit_count() >= 4)
    pending = {}

    def go(av, I):
        while av:
            b = av & -av
            av ^= b
            J = I | b
            s = J.bit_count()
            if s >= 4:
                K = J & hi
                if (s == 4 and K.bit_count() == 4) or (s > 4 and s + K.bit_count() >= 7):
                    return True
                if s == 4 and K.bit_count() == 3:
                    if K & top:
                        return True
                    for i in bits(K):
                        k = K ^ (1 << i)
                        if pending.setdefault(k, i) != i:
                            return True
            if go(av & ~a[b.bit_length() - 1], J):
                return True
        return False

    return go((1 << n) - 1, 0)


@lru_cache(None)
def possible_links(n, low):
    if n == 1:
        return {(0,)} if low == 0 else set()
    result = set()
    for a in possible_links(n - 1, max(0, low - 1)):
        degrees = tuple(m.bit_count() for m in a)
        edges = tuple(cliques(a, 2))
        # Attach a minimum-degree vertex. Deleting it lowers
        # each other degree by at most one.
        for d in range(low, min(degrees) + 2):
            required = sum(1 << i for i, t in enumerate(degrees) if t < d)
            left = d - required.bit_count()
            if left < 0:
                continue
            for extension in combinations(bits(((1 << (n - 1)) - 1) ^ required), left):
                m = required | sum(1 << i for i in extension)
                if any(m & t == t for t in edges):
                    continue
                b = tuple(z | (((m >> i) & 1) << (n - 1)) for i, z in enumerate(a)) + (m,)
                if not succeeds(b):
                    result.add(representative(b))
    return result


def good_five(a, v):
    # The spoke to the centre v has exactly two common neighbours.
    rest = bits(((1 << len(a)) - 1) ^ a[v] ^ (1 << v))
    for ids in combinations(rest, 5):
        h = remap(a, ids)
        if edgecount(h) <= 3 or sorted(x.bit_count() for x in h) == [0, 2, 2, 2, 2]:
            return True
    return False


def has_four(a):
    for J in combinations(range(len(a)), 4):
        if any((a[i] >> j) & 1 for i, j in combinations(J, 2)):
            continue
        if sum(a[i].bit_count() >= 4 for i in J) >= 2:
            return True
    return False


def finish():
    eq = {}
    for n in range(8, 14):
        L = possible_links(n, 2)
        require(all(2 * edgecount(a) <= 3 * n for a in L), ("positive", n))
        boundary = [a for a in L if 2 * edgecount(a) == 3 * n]
        for a in sorted(boundary):
            states = failed(a)
            if states:
                eq[a] = states
        print(
            "degree",
            n,
            "links",
            len(L),
            "max edges",
            max(map(edgecount, L)),
            "tight",
            len(boundary),
            "with failures",
            sum(len(a) == n for a in eq),
            flush=True,
        )
    require(Counter(map(len, eq)) == {8: 2, 10: 3}, "equality list")
    total = 0
    for a, states in eq.items():
        print(a, len(states))
        for v, x in enumerate(a):
            if x.bit_count() == 2:
                require(good_five(a, v), ("reserve", a, v))
                total += 1
        if len(a) == 10:
            require(has_four(a), ("independent four", a))
    print("two-neighbour spokes", total)
    keep = {a: (1 << len(p)) - 1 for a, p in eq.items() if len(a) == 8}
    links = {a: tuple(root_blocks(a, eq[a], i) for i in range(8)) for a in keep}
    for _ in range(10):
        print("transfer", len(keep), sum(m.bit_count() for m in keep.values()))
        if not keep:
            return
        keep = filter_states(links, keep)
    raise ArithmeticError("transfer did not finish")


if __name__ == "__main__":
    four_cycle()
    overlays()
    finish()
    print("Leaf checks passed.")
