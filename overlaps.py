"""The fixed point of the shared-trace test in PROOF.md, section 6.

An anchor has label 0..3. A trace is its bit mask on the anchors.
A row is the sorted multiset of nonempty traces of size at least two.
"""

from itertools import combinations, combinations_with_replacement, permutations

Q = range(4)
PAIRS = tuple((1 << i) | (1 << j) for i, j in combinations(Q, 2))
OPPOSITE = tuple(15 ^ (1 << i) for i in Q)
RENAME = tuple(
    {s: sum(1 << perm[i] for i in Q if s & (1 << i)) for s in range(16)} for perm in permutations(Q)
)


def bits(mask):
    while mask:
        value = mask & -mask
        yield value.bit_length() - 1
        mask ^= value


def images(row):
    return {tuple(sorted(rename[t] for t in row)) for rename in RENAME}


def admissible(row):
    for i in Q:
        signatures = set()
        for j in Q:
            if j == i:
                continue
            edge = (1 << i) | (1 << j)
            sig = tuple(k for k, t in enumerate(row) if (t & edge) == edge)
            if sig in signatures:
                return False
            signatures.add(sig)
            if not sig and (OPPOSITE[i] not in row or OPPOSITE[j] not in row):
                return False
    return True


def initial():
    for weight in range(6, 9):
        for triples in range(weight // 2 + 1):
            pairs = weight - 2 * triples
            for top in combinations_with_replacement(OPPOSITE, triples):
                for base in combinations_with_replacement(PAIRS, pairs):
                    row = tuple(sorted(base + top))
                    if admissible(row) and row == min(images(row)):
                        yield row


def assignments(row):
    # Store only adjacencies known in the projected graph. Unknown edges
    # never affect comparisons on two or more retained anchors.
    possible = [
        (u + 4, v + 4)
        for u, v in combinations(range(len(row)), 2)
        if (row[u] & row[v]).bit_count() >= 2 and not (row[u] == row[v] and row[u] in OPPOSITE)
    ]
    base = list(OPPOSITE) + list(row)
    for v, trace in enumerate(row, start=4):
        for a in bits(trace):
            base[a] |= 1 << v
    for mask in range(1 << len(possible)):
        adj = base.copy()
        for edge in bits(mask):
            u, v = possible[edge]
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        yield adj


def make_index(rows):
    index = {}
    for row in rows:
        for image in images(row):
            # In a neighbouring clique the old anchors come first.
            for old in (3, 7):
                projection = tuple(s for s in image if (s & old).bit_count() >= 2)
                index.setdefault((old, projection), []).append(image)
    return index


def compatible(row, adj, index):
    cap = [0] * 4 + [6 if s in OPPOSITE else 8 for s in row]
    for i, j in combinations(Q, 2):
        neighbours = adj[i] & adj[j]
        block = OPPOSITE[i] in row and OPPOSITE[j] in row
        for x, y in combinations(bits(neighbours), 2):
            if not adj[x] & (1 << y):
                continue
            if neighbours & adj[x] & adj[y]:
                return False  # K5
            if y < 4:
                continue  # Q itself
            clique = (i, j, x, y)
            old = 3 if x >= 4 else 7
            visible = []
            for v in range(len(adj)):
                if v in clique:
                    continue
                trace = sum(1 << k for k, u in enumerate(clique) if adj[v] & (1 << u))
                if (trace & old).bit_count() >= 2:
                    visible.append(trace)
            matches = index.get((old, tuple(sorted(visible))))
            if not matches:
                return False
            if any(14 in candidate and 13 in candidate for candidate in matches):
                block = True
            for k, v in enumerate(clique):
                if v < 4:
                    continue
                spent = min(
                    sum(1 for s in candidate if (s & (1 << k)) and (s & old))
                    for candidate in matches
                )
                cap[v] = min(cap[v], 8 - spent)
        if not block:
            possible = [u for u in bits(neighbours) if not adj[u] & neighbours]
            if not possible:
                return False
            if len(possible) == 1:
                (u,) = possible
                cap[u] = min(cap[u], 7)
    for v, t in enumerate(row, start=4):
        cap[v] = min(cap[v], 11 - adj[v].bit_count())
        for i in bits(t):
            cap[v] = min(cap[v], 8 - (adj[v] & adj[i] & ~15).bit_count())
    weight = sum(t.bit_count() - 1 for t in row)
    triples = weight - len(row)
    repeated = sum(cap[v] * (t.bit_count() - 1) for v, t in enumerate(row, start=4))
    return weight < 8 or repeated + triples >= 53


def solve():
    rows = list(initial())
    counts = [len(rows)]
    while True:
        index = make_index(rows)
        surviving = [
            row for row in rows if any(compatible(row, adj, index) for adj in assignments(row))
        ]
        counts.append(len(surviving))
        if surviving == rows:
            return counts, rows
        rows = surviving


def main():
    counts, rows = solve()
    print("Profiles per pass", counts)
    print("Fixed point", ["".join(format(t, "x") for t in row) for row in rows])
    if counts != [52, 48, 20, 6, 6]:
        raise ArithmeticError("Unexpected projection counts")
    has_triple = [row for row in rows if any(t in OPPOSITE for t in row)]
    if has_triple != [tuple(sorted(PAIRS + (7,)))]:
        raise ArithmeticError("Unexpected triple case")


if __name__ == "__main__":
    main()
