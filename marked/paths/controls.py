"""Independent tiny-host controls for the simultaneous-colouring checker."""

import struct
import subprocess
import sys
import tempfile
from itertools import combinations as choose
from pathlib import Path
from random import Random

sys.path.insert(0, str(Path(__file__).resolve().parent))
from endpoints import check_endpoints
from links13 import bits, cliques
from twosets import restrictions

EDGES = list(choose(range(10), 2))
ALL = (1 << 45) - 1


def mask(edges):
    return sum(1 << EDGES.index(tuple(sorted(e))) for e in edges)


MARK = mask((i, i + 1) for i in range(0, 10, 2))


def subsets(t):
    x = t
    while True:
        yield x
        if not x:
            return
        x = (x - 1) & t


def feasible(W, groups):
    vertices = range(10)
    cliques = []
    triangles = []
    for k in range(2, 6):
        for v in choose(vertices, k):
            m = mask(choose(v, 2))
            if m & ~W:
                continue
            if k == 5:
                return True
            if k == 3:
                triangles.append(m)
            if all(any(mask([(i, j)]) & ~W for j in v) for i in vertices if i not in v):
                cliques.append(m)
    cuts = [(w, r) for H, events, _ in groups for w, r in events if W & H == w]
    for q in subsets(W & ~MARK):
        red = q | MARK
        if any((red & t) == t for t in triangles):
            continue
        if not all(red & m for m in cliques):
            continue
        if any(red & w == r for w, r in cuts):
            continue
        return True
    return False


def run(program, data, free, groups, want, args=None):
    raw = [MARK, len(groups)]
    for H, events, roots in groups:
        raw.extend((H, len(events), len(roots)))
        for g, r in events:
            raw.extend((g, r))
        raw.extend(roots)
    data.write_bytes(struct.pack("<" + "Q" * len(raw), *raw))
    if args is None:
        args = (1, 1 << free.bit_count(), 0)
    out = subprocess.run(
        [str(program.resolve()), str(data), *map(str, args)], capture_output=True, check=False
    )
    if out.returncode != (0 if want else 2):
        raise ArithmeticError((want, groups, out.returncode, out.stdout, out.stderr))
    return want


def chord_test():
    # A six-cycle without chord restrictions fails on the octahedron.
    a = (48, 40, 24, 6, 5, 3)
    marks = [tuple(bits(w)) for w in cliques(a, 2)]
    try:
        check_endpoints(6, marks)
    except ArithmeticError as e:
        if e.args[0][-1][0] != "fail":
            raise
    else:
        raise ArithmeticError("unrestricted cycle accepted")
    cuts = restrictions(a)
    if len(cuts) != 9:
        raise ArithmeticError("cycle types")
    for row in cuts:
        check_endpoints(6, marks, row)
    print("unrestricted six-cycle rejected, checked all nine chord restrictions", flush=True)


def main():
    chord_test()
    program = (
        Path(sys.argv[1])
        if sys.argv[1:]
        else Path(__file__).with_name("close.exe" if sys.platform == "win32" else "close")
    )
    if not program.is_file():
        raise ValueError("compile close.cpp first")
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "small.bin"
        x = mask([(0, 2)])
        w = MARK | x
        groups = [(ALL, [(w, MARK)], [w])]
        run(program, path, 0, groups, True)
        run(program, path, 0, groups, False, (2, 1, 0))
        run(program, path, 0, groups, False, (1, 2, 0))
        run(program, path, 0, groups, False, (1, 1, 1))
        run(program, path, 0, [(ALL, [(w, w)], [w])], False)
        rng = Random(51951)
        good = bad = 0
        pool = [e for e in EDGES if not MARK & mask([e])]
        for i in range(80):
            extra = rng.sample(pool, 8)
            fixed = MARK | mask(extra[:5])
            free = mask(extra[5:])
            groups = [(ALL ^ free, [(fixed, MARK)], [fixed])]
            for _ in range(4):
                domain = MARK | mask(rng.sample(extra, rng.randint(2, 8)))
                cuts = []
                for _j in range(3):
                    g = (fixed | rng.choice(list(subsets(free)))) & domain
                    r = MARK | rng.choice(list(subsets(g & ~MARK)))
                    if rng.random() < 0.30:
                        r = g
                    cuts.append((g, r))
                groups.append((domain, cuts, []))
            want = all(feasible(fixed | q, groups) for q in subsets(free))
            run(program, path, free, groups, want)
            if want:
                good += 1
            else:
                bad += 1
        if not good or not bad:
            raise ArithmeticError("one-sided controls")
        print(
            "small instances passed", good, "rejected", bad, "wrong totals rejected", 3, flush=True
        )


if __name__ == "__main__":
    main()
