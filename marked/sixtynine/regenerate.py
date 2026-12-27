"""Optional search with SciPy. Verification only needs the integer output."""

from pathlib import Path
from math import ceil
from charges import verify


def search(data):
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix

    vertices, triangles = data
    variables = {}
    cost = []
    rhs = []
    coord = []

    def index(label):
        if label not in variables:
            variables[label] = len(cost)
            cost.append(1 if label[0] == "abs" else 0)
        return variables[label]

    def add(expr, bound=0):
        i = len(rhs)
        rhs.append(bound)
        coord.extend((i, index(k), x) for k, x in expr)

    slots = sorted({t for c, row in vertices for t in row})
    for c, row in vertices:
        add([(("upper", t), 1) for t in row], 400 * c - 1)
    for t in slots:
        a, across, around = t
        for b in across:
            add([((a, b, c), 1) for c in around] + [(("upper", t), -1)])
    for tri in triangles:
        add([(t, -1) for t in tri])
    keys = sorted(k for k in variables if len(k) == 3)
    for k in keys:
        for sign in (-1, 1):
            add([(k, sign), (("abs", k), -1)])
    ii, jj, vv = zip(*coord)
    M = coo_matrix((vv, (ii, jj)), shape=(len(rhs), len(cost))).tocsr()
    res = linprog(cost, A_ub=M, b_ub=rhs, bounds=(None, None), method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    for k in (64, 128, 256):
        prices = {t: ceil(k * res.x[variables[t]] - 1e-7) for t in keys}
        prices = {t: n for t, n in prices.items() if n}
        try:
            verify(data, 400 * k, prices)
        except (AssertionError, ValueError, RuntimeError):
            continue
        return 400 * k, prices
    raise RuntimeError("try a different rounding factor")


def save(data, path):
    scale, prices = search(data)
    with Path(path).open("w", encoding="ascii", newline="\n") as out:
        print(scale, file=out)
        for t, w in sorted(prices.items()):
            print(*t, w, file=out)
