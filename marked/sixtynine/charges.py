"""An integer certificate, with one price per directed triangle incidence."""

from itertools import product
from pathlib import Path
from census import bits, report, require, size


def role(label):
    family, p = label[:2]
    require(2 <= p <= 9, "page count")
    return 10 * family + p


def prepare(states):
    angles = set()
    pairs = set()
    vertices = set()
    for A, entries in states:
        tags = tuple(role(a) for a, k, S in entries)
        signature = []
        for i, (a, k, S) in enumerate(entries):
            c = tags[i]
            across = tuple(sorted({role(b) for b in S}))
            around = tuple(sorted(tags[j] for j in bits(A[i])))
            require(across and all(d % 10 == c % 10 for d in across), "incompatible pages")
            angles.update((c, e) for e in around)
            pairs.update((c, d) for d in across)
            signature.append((c, across, around))
        vertices.add((3 * len(A) - 2 * size(A), tuple(sorted(signature))))
    # In a triangle each corner contributes two directed incidences.
    triangles = set()
    for (a, b), (c, d), (e, f) in product(angles, repeat=3):
        if (a, c) in pairs and (b, e) in pairs and (d, f) in pairs:
            triangles.add(
                tuple(sorted(((a, c, b), (b, e, a), (c, a, d), (d, f, c), (e, b, f), (f, d, e))))
            )
    require(vertices and triangles, "nonempty catalogue")
    report("Final tests", len(vertices), len(angles), len(pairs), len(triangles))
    return sorted(vertices), sorted(triangles)


def read_prices(path):
    lines = Path(path).read_text(encoding="ascii").splitlines()
    scale = int(lines[0])
    require(scale > 0, "unit")
    prices = {}
    for line in lines[1:]:
        a, b, c, w = map(int, line.split())
        require((a, b, c) not in prices, "duplicate")
        prices[a, b, c] = w
    return scale, prices


def verify(data, scale, prices):
    vertices, triangles = data
    require(type(scale) is int and scale > 0, "positive integer unit")
    require(all(type(w) is int for w in prices.values()), "integer prices")
    low = min(sum(prices.get(key, 0) for key in tri) for tri in triangles)
    require(low >= 0, "triangle loses charge")
    worst = {}
    for cost, row in vertices:
        for record in row:
            if record in worst:
                continue
            a, across, around = record
            worst[record] = max(sum(prices.get((a, b, c), 0) for c in around) for b in across)
    margin = min(scale * cost - sum(worst[r] for r in row) for cost, row in vertices)
    require(margin > 0, "vertex price exceeds budget")
    report(
        "Integer audit",
        len(prices),
        "entries, unit",
        scale,
        "minimum triangle sum",
        low,
        "minimum vertex slack",
        margin,
    )
    return margin
