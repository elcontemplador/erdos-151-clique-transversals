"""Compare both finite calculations graph by graph and state by state.

Python 3.10+ and python-sat. See CHECKS.md for how to run it.
"""

import runpy
from pathlib import Path
from types import SimpleNamespace


def program(name):
    return SimpleNamespace(**runpy.run_path(str(Path(__file__).with_name(name))))


one = program("links13.py")
two = program("audit13.py")


def as_mask(a):
    return tuple(sum(1 << j for j in row) for row in a)


def iso(source, dest):
    """Find an explicit isomorphism by degree-filtered backtracking."""
    n = len(source)
    if n != len(dest):
        raise ValueError("order")

    def go(taken):
        i = len(taken)
        if i == n:
            return taken
        for v in range(n):
            if v in taken or dest[v].bit_count() != len(source[i]):
                continue
            if all((j in source[i]) == bool(dest[v] >> x & 1) for j, x in enumerate(taken)):
                out = go(taken + [v])
                if out is not None:
                    return out
        return None

    ids = go([])
    if ids is None or one.induced(dest, ids) != as_mask(source):
        raise ValueError("graph mismatch")
    return ids


def main():
    cover = set()
    bank, _totals = two.labelled(lambda g: cover.add(one.representative(as_mask(g))))
    print("Independently generated graph types", len(cover), flush=True)
    links, live = one.enumerate_links()
    expected = set()
    for n in range(3, 14):
        one.graphs.cache_clear()
        expected.update(one.graphs(n, 13 if n >= 9 else n * (n - 1) // 2, 2))
    if cover != expected or len(cover) != 9941:
        raise ValueError("coverage mismatch")
    print("All 9941 graphs covered.", flush=True)
    target = {}
    for graph in links:
        edge_ix = {e: i for i, e in enumerate(one.cliques(graph, 2))}
        colour_ix = {col: i for i, col in enumerate(one.failed(graph))}
        target[graph] = edge_ix, colour_ix

    maps = {}
    for a, (weight, states) in bank.items():
        g = one.representative(as_mask(a))
        p = iso(a, g)
        edges, positions = target[g]
        index = []
        for state in states:
            m = sum(1 << edges[(1 << p[u]) | (1 << p[v])] for u, v in state)
            index.append(positions[m])
        if len(set(index)) != len(index) or len(index) != len(positions):
            raise ValueError("different initial states")
        maps[a] = g, index

    initial = live
    progress = []
    while True:
        progress.append(live)
        after = one.filter_states(links, live)
        if after == live:
            break
        live = after
    one.conclusion(live)
    progress.extend(one.equality_rounds(links, initial))
    current = 0

    def compare(active):
        nonlocal current
        expected = progress[current]
        if {maps[a][0] for a in active} != set(expected):
            raise ValueError("different surviving links")
        for a, (g, ix) in maps.items():
            kept = active.get(a, set())
            if sum(1 << ix[i] for i in kept) != expected.get(g, 0):
                raise ValueError("different surviving states")
        print("Exact agreement at stage", current, flush=True)
        current += 1

    two.check(bank, compare)
    if len(progress) != current or current != 8:
        raise ValueError("round count")
    print("Agreement on every graph and every boundary state.")


if __name__ == "__main__":
    main()
