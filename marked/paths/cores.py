"""List all possible failures on a ten-point marked core.
The native verifier handles arbitrary completions of the remaining pairs.
See PAIRS.md. There are no input data files.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import struct
import subprocess
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations
from tempfile import TemporaryDirectory

from endpoints import sites
from links13 import (
    bits,
    cliques,
    colour_data,
    complete,
    failed,
    graphs,
    induced,
    legal_spokes,
    maximal,
    relabel,
)
from marks import require
from profiles import run
from window import labelings

vtx = tuple(range(10))
edges = tuple(combinations(vtx, 2))
idmap = {v: 1 << j for j, v in enumerate(edges)}


def pair(i, j):
    return idmap[min(i, j), max(i, j)]


def mask(t):
    return sum(pair(i, j) for i, j in combinations(t, 2))


def image(M):
    return sum(pair(*bits(e)) for e in M)


def two(v):
    return tuple(tuple(bits(e)) for e in cliques(v, 2))


@lru_cache(None)
def links():
    keep = []
    for a in graphs(8, 28, 2):
        if any(complete(a, m) for m in a):
            continue
        ee = two(a)
        for r in failed(a):
            H = [0] * 8
            T = []
            for j in bits(r):
                u, w = ee[j]
                H[u] |= 1 << w
                H[w] |= 1 << u
                T.append((u, w))
            keep.append((ee, tuple(T), tuple(H)))
    return keep


def embeddings(v, adj):
    domain = sum(1 << j for j in v)
    n = len(v)
    order = []
    exposed = []
    active = 0
    while len(order) < n:
        i = max(
            (i for i in v if not active >> i & 1),
            key=lambda j: ((adj[j] & active).bit_count(), (adj[j] & domain).bit_count()),
        )
        order.append(i)
        exposed.append(tuple(bits(adj[i] & active)))
        active |= 1 << i

    def branch():
        mp = [-1] * 10
        inv = [-1] * 8

        def rec(pos, available):
            if not available:
                yield (
                    sum(pair(inv[u], inv[w]) for u, w in ee),
                    sum(pair(inv[u], inv[w]) for u, w in red),
                )
                return
            opts = available
            for w in exposed[pos]:
                opts &= L[mp[w]]
            d = order[pos]
            for j in bits(opts):
                inv[j] = d
                mp[d] = j
                yield from rec(pos + 1, available ^ (1 << j))

        for ee, red, L in links():
            yield from rec(0, 255)

    return set(branch())


def single(g, group):
    M = sites(g)
    for T in combinations(vtx, 8):
        if min(tuple(sorted(p[j] for j in T)) for p in group) != T:
            continue
        yield mask(T), embeddings(T, M)


@lru_cache(None)
def corners():
    # Order the seven endpoints as four common and three exclusive.
    # Record the projections of the weakly legal spokes on the first four.
    runs = set()
    for a in graphs(8, 28, 2):
        if any(complete(a, m) for m in a):
            continue
        fs = failed(a)
        if not fs:
            continue
        E = list(cliques(a, 2))
        for w in range(8):
            c = a[w]
            if c.bit_count() != 4:
                continue
            base = list(bits(c)) + list(bits(255 ^ c ^ (1 << w)))
            B = induced(a, base)
            edges, red, ok = colour_data(B)
            demands = tuple(relabel(h, base) for h in maximal(a) if not h >> w & 1)
            weak = tuple(legal_spokes(B, demands, edges, red, ok))
            source = [E.index(sum(1 << base[i] for i in bits(e))) for e in edges]
            for state in {relabel(s, source) for s in fs}:
                patterns = {m & 15 for m, ts in weak if ts >> state & 1}
                require(patterns, "empty weak list")
                for P in permutations(range(4)):

                    def move(i, P=P):
                        return P[i] if i < 4 else i

                    def tr(h):
                        return sum(1 << move(i) for i in bits(h))

                    rows = tuple(sorted((tr(e), bool(state >> i & 1)) for i, e in enumerate(edges)))
                    choices = tuple(sorted(map(tr, patterns)))
                    runs.add((rows, choices))
    return sorted(runs)


def pair_failures(g, profiles):
    if g != "442":
        require(not profiles, "unhandled pair")
        return
    M = image(cliques(sites(g), 2))
    for c, a, b, z, p, marks in profiles:
        require((c, a, b, z) == (4, 3, 3, 0), "pair geometry")
        seq = next(labelings(g, marks))
        iv = {v: k for k, v in enumerate(seq)}
        U = tuple(iv[i] for i in range(4))
        X = tuple(iv[i] for i in range(4, 7))
        Y = tuple(iv[i] for i in range(7, 10))
        H = mask(U + X) | mask(U + Y)

        def candidates(W, U=U):
            rows = defaultdict(set)
            target = M & mask(U + W)
            for pattern, choices in corners():
                page = tuple((e, q) for e, q in pattern if e < 16)
                for P in permutations(W):
                    arr = U + P

                    def change(e, arr=arr):
                        i, j = bits(e)
                        return pair(arr[i], arr[j])

                    r = sum(change(e) for e, b in pattern if b)
                    if target & ~r:
                        continue
                    rows[page].add((sum(change(e) for e, b in pattern), r, choices))
            return rows

        @lru_cache(None)
        def joins(need, x, y):
            for i in x:
                for j in y:
                    if not i & j:
                        return True
                    if all(q & (i | j) for q in need):
                        return True
            return False

        left = candidates(X)
        right = candidates(Y)
        bad = set()
        for page in left.keys() & right.keys():
            # The common graph has no triangle. Singletons stand
            # for a maximal triangle with both ordinary centres.
            need = [e for e, b in page if not b]
            need.extend(1 << i for i in range(4) if not any(e >> i & 1 for e, b in page))
            for w, s, x in left[page]:
                for f, r, y in right[page]:
                    if not joins(tuple(need), x, y):
                        bad.add((w | f, s | r))
        yield H, bad


def prepare(g, profiles, output):
    def mapping(seq):
        parts = []
        for i in range(0, 45, 9):
            zz = [0]
            for u, v in edges[i : i + 9]:
                w = pair(seq[u], seq[v])
                zz += [q | w for q in zz]
            parts.append(zz)
        return lambda code: (
            parts[0][code & 511]
            | parts[1][(code >> 9) & 511]
            | parts[2][(code >> 18) & 511]
            | parts[3][(code >> 27) & 511]
            | parts[4][code >> 36]
        )

    mark = tuple(cliques(sites(g), 2))
    group = list(labelings(g, mark))
    sym = [mapping(x) for x in group]
    M = image(mark)
    rows = list(single(g, group)) + list(pair_failures(g, profiles))
    result = defaultdict(set)
    for H, ys in rows:
        for permute in sym:
            dom = permute(H)
            # Every labelling in the same eight-point domain was already
            # enumerated. Different automorphisms give the very same set.
            if H.bit_count() == 28 and dom in result:
                continue
            result[dom].update((permute(w), permute(r)) for w, r in ys)
    print(g, len(result), sum(map(len, result.values())), flush=True)
    bysize = Counter()
    nfull = 0
    size = 0
    with output.open("wb") as stream:
        put = lambda *x: stream.write(struct.pack("<" + "Q" * len(x), *x))
        put(M, len(result))
        for H, r in sorted(result.items()):
            ordered = sorted(r)
            keep = [f for f in sym if f(H) == H] if min(f(H) for f in sym) == H else []
            roots = set()
            if keep:
                images = {w for w, x in r}
                for w in sorted(images):
                    if min(f(w) for f in keep) == w:
                        roots.add(w)
            free = ((1 << 45) - 1) & ~(M | H)
            nfull += len(roots) << free.bit_count()
            size += len(roots)
            bysize[(H.bit_count(), free.bit_count())] += len(roots)
            put(H, len(ordered), len(roots))
            for w, x in ordered:
                if w & ~H or x & ~w or M & H & ~x:
                    raise ValueError("fragment")
                put(w, x)
            for w in sorted(roots):
                put(w)
    print("master", g, len(sym), size, nfull, bysize, flush=True)

    return size, nfull, sum(map(len, result.values()))


TOTALS = {
    "433": (13287, 217186304, 419316, 7363307),
    "442": (19316, 247020544, 696660, 8823784),
    "22222": (439, 16515072, 3689160, 418338),
}


def cores(g, profiles, program):
    a, b, c, k = TOTALS[g]
    with TemporaryDirectory() as name:
        fn = Path(name) / "cores.bin"
        require(prepare(g, profiles, fn) == (a, b, c), "fragment counts")
        subprocess.run([str(program.resolve()), str(fn), str(a), str(b), str(k)], check=True)


def seven():
    require(all(not failed(a) for a in graphs(7, 21, 0)), "failed on seven positions")
    print("All seven-vertex links admit spokes.", flush=True)


def binary():
    return Path(__file__).with_name("close.exe" if sys.platform == "win32" else "close")


if __name__ == "__main__":
    seven()
    for g in sys.argv[1:] or list(TOTALS):
        cores(g, run(g), binary())
