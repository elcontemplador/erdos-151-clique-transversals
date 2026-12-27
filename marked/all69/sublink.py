"""Pass to an edge-minimal certificate obstruction inside the K4-free support.
G may still have four-cliques. Retain the graph on the common pages in G.
"""

from bindings import (
    lru_cache,
    bits,
    report,
    size,
    require,
    defaultdict,
    induced,
    choose,
    successful,
    representative,
    robust,
    has_triangle,
)
from reserves import caps
from census import can_meet_eight, basic, triples, subgraphs
import network


@lru_cache(None)
def tags(z):
    s, L, A, h = z
    return tuple(
        (
            a.bit_count(),
            len(A),
            (d := k.bit_count()) - a.bit_count(),
            s,
            *(x + d + s for x in t),
            m > 8,
        )
        for a, k, t, m in zip(A, L, caps(L), h)
    )


@lru_cache(None)
def ok(A):
    if min(map(int.bit_count, A)) < 2 or not robust(A):
        return None
    h = tuple(
        9 if k.bit_count() == 4 and not can_meet_eight(A, i) else max(8, k.bit_count() + 4)
        for i, k in enumerate(A)
    )
    return h


def first(V):
    """Choose a subset of the old neighbours and then any admissible sublink."""
    starts = set()
    for s, L, A in V:
        require(not has_triangle(A), "old link must be triangle-free")
        for h in range(8, len(L) + 1):
            for ix in choose(range(len(A)), h):
                a = induced(A, ix)
                if ok(a):
                    starts.add((s, induced(L, ix), a))
    report("base", len(starts))
    full = set()
    for s, L, A in starts:
        for B in subgraphs(A):
            h = ok(B)
            if not h:
                continue
            if not s and 7 * len(A) + 4 * size(L) - 2 * size(B) + sum(h) - 8 * len(A) > 118:
                continue
            full.add((s, L, B, h))
    require((len(starts), len(full)) == (4614, 21460), "link subsets")
    return full


@lru_cache(None)
def canonical(A, L):
    # Refine in A first. Skip a pair of twins only if they are twins in both layers.
    a = A

    def branch(parts):
        while True:
            new = []
            for group in parts:
                if group.bit_count() == 1:
                    new.append(group)
                    continue
                bins = defaultdict(int)
                for i in bits(group):
                    key = tuple((a[i] & block).bit_count() for block in parts)
                    bins[key] |= 1 << i
                new.extend(bins[key] for key in sorted(bins))
            if len(new) == len(parts):
                break
            parts = new
        if len(parts) == len(a):
            order = [x.bit_length() - 1 for x in parts]
            return induced(a, order), induced(L, order)
        j = min(
            (j for j, s in enumerate(parts) if s.bit_count() > 1),
            key=lambda j: parts[j].bit_count(),
        )
        group = parts[j]
        answers = []
        seen = set()
        for u in bits(group):
            b = 1 << u
            # Open or closed twins can be interchanged in this block.
            keys = {(0, a[u], L[u]), (1, a[u] | b, L[u] | b)}
            if keys & seen:
                continue
            seen |= keys
            answers.append(branch(parts[:j] + [b, group ^ b] + parts[j + 1 :]))
        return min(answers)

    return branch([(1 << len(a)) - 1])


def narrow(S):
    out = set()
    for s, L, A, m in S:
        b, g = canonical(A, L)
        r = ok(b)
        row = s, g, b, r
        pre = [basic(u.bit_count(), v.bit_count(), d) for u, v, d in zip(g, b, r)]
        if successful(triples(g, s), pre):
            continue
        out.add(row)
    require(len(out) == 2790, "two-layer census")
    return sorted(out)


@lru_cache(None)
def sign(g):
    if not any(g):
        return ()
    return representative(g)


@lru_cache(None)
def labels(z):
    s, L, A, h = z
    full = tags(z)
    return tuple(t[:-1] + (sign(induced(L, tuple(bits(r)))), t[-1]) for r, t in zip(A, full))


def compatible(a, b):
    return a[-2] == b[-2] and network.compatible(a, b)


def check_basic(S):
    # This is needed even on the incidences with just two exterior vertices.
    profiles = {t for z in S for t in tags(z)}
    require(len(profiles) == 129, "basic score profiles")
    for t in profiles:
        p, h, d, s, x, y, w, m = t
        require(all(a >= b for a, b in zip((x, y, w), basic(p, p, h))), ("lower score", t))
    report("Score profiles confirmed", len(profiles), sum(len(z[2]) for z in S))


def build(V):
    S = first(V)
    check_basic(S)
    G = network.build(narrow(S), labels, compatible)
    counts = (len(G.index), len(G.info), sum(map(len, G.mates)))
    require(counts == (1907, 10226, 1923131), "directed labels")
    dense = 0
    extra = 0
    for z, col in G.index.items():
        s, L, A, h = z
        if 2 * size(A) < 3 * len(A):
            continue
        dense += 1
        for i, k in enumerate(col):
            if A[i].bit_count() != 4:
                continue
            if G.info[k][-2]:
                require(size(G.info[k][-2]) == 1, "one edge on the four pages")
                extra += 1
    require((dense, extra) == (38, 4), "dense links")
    return G
