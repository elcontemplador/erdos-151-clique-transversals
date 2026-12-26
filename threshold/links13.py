"""Small-link calculation for the local certificate theorem. Python 3.10+.

Graphs are tuples of adjacency bit masks. No input files or dependencies.
A mask of colourings has bit b set for the colouring with red edge set b.
Run python3 -I -B links13.py, also from a directory other than this one.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations


def require(condition, note):
    if not condition:
        raise ValueError(note)


def bits(m):
    while m:
        bit = m & -m
        yield bit.bit_length() - 1
        m -= bit


def induced(a, order):
    return tuple(sum(1 << j for j, v in enumerate(order) if a[u] >> v & 1) for u in order)


def representative(a):
    """Refine and individualize. Every return value is an actual relabelling."""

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
            return induced(a, [x.bit_length() - 1 for x in parts])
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
            keys = {(0, a[u]), (1, a[u] | b)}
            if keys & seen:
                continue
            seen |= keys
            answers.append(branch(parts[:j] + [b, group ^ b] + parts[j + 1 :]))
        return min(answers)

    return branch([(1 << len(a)) - 1])


def complete(a, q):
    return all(a[v] & q == q ^ (1 << v) for v in bits(q))


def cliques(a, k):
    for vertices in combinations(range(len(a)), k):
        q = sum(1 << i for i in vertices)
        if complete(a, q):
            yield q


def maximal(a):
    # All links under consideration are K4-free.
    full = (1 << len(a)) - 1
    for k in (3, 2, 1):
        for q in cliques(a, k):
            ext = full
            for v in bits(q):
                ext &= a[v]
            if not ext:
                yield q


@lru_cache(None)
def graphs(n, cap, low):
    """Unlabelled K4-free graphs with at most cap edges, minimum degree >= low."""
    if n == 1:
        return {(0,)} if low == 0 and cap >= 0 else set()
    if n * low > 2 * cap:
        return set()
    result = set()
    for a in graphs(n - 1, cap - low, max(0, low - 1)):
        degrees = tuple(m.bit_count() for m in a)
        room = cap - sum(degrees) // 2
        triangles = tuple(cliques(a, 3))
        # Attach a minimum-degree vertex. Deleting one loses at least
        # low edges and lowers every other degree by at most one.
        for d in range(low, min(room, min(degrees) + 1) + 1):
            required = sum(1 << i for i, t in enumerate(degrees) if t < d)
            left = d - required.bit_count()
            if left < 0:
                continue
            for extension in combinations(bits(((1 << (n - 1)) - 1) ^ required), left):
                m = required | sum(1 << i for i in extension)
                if any(m & t == t for t in triangles):
                    continue
                b = tuple(z | (((m >> i) & 1) << (n - 1)) for i, z in enumerate(a)) + (m,)
                result.add(representative(b))
    return result


@lru_cache(None)
def tables(k):
    universe = (1 << (1 << k)) - 1
    red = tuple((universe // ((1 << (1 << i)) + 1)) << (1 << i) for i in range(k))
    return universe, red


def colour_data(a):
    edges = tuple(cliques(a, 2))
    universe, red = tables(len(edges))
    good = universe
    for q in cliques(a, 3):
        all_red = universe
        for e, r in zip(edges, red):
            if q & e == e:
                all_red &= r
        good &= ~all_red
    return edges, red, good


def legal_spokes(a, demands, edges, red, good):
    """For each spoke subset S, return all boundary colourings allowing it."""

    def seen(q):
        out = 0
        for e, r in zip(edges, red):
            if q & e == e:
                out |= r
        return out

    needed = [(q, seen(q)) for q in demands]
    for s in range(1 << len(a)):
        row = good & ~seen(s)
        if not row:
            continue
        for q, hit in needed:
            if not q & s:
                row &= hit
                if not row:
                    break
        if row:
            yield s, row


def failed(a):
    demands = tuple(maximal(a))
    # A boundary-independent solution immediately rules out this link.
    for s in range(1 << len(a)):
        if all(not (a[u] & s) for u in bits(s)) and all(q & s for q in demands):
            return ()
    edges, red, good = colour_data(a)
    fail = good
    for _, row in legal_spokes(a, demands, edges, red, good):
        fail &= ~row
        if not fail:
            break
    return tuple(bits(fail))


def relabel(s, index):
    return sum(1 << j for j, old in enumerate(index) if s >> old & 1)


@lru_cache(None)
def maps(page, shade):
    """All orders giving a least coloured adjacency table on the common pages."""
    pairs = tuple(cliques(page, 2))
    rows = []
    best = None
    for order in permutations(range(len(page))):
        result = induced(page, order)
        old_ids = [pairs.index(sum(1 << order[j] for j in bits(e))) for e in cliques(result, 2)]
        key = result, relabel(shade, old_ids)
        if best is None or key < best:
            best, rows = key, []
        if key == best:
            rows.append(tuple(relabel(s, order) for s in range(1 << len(page))))
    return best, tuple(rows)


def root_blocks(a, states, w):
    """Remove w from the link of v. Which red spokes can v have, omitting vw?"""
    common = list(bits(a[w]))
    c = len(common)
    others = [u for u in range(len(a)) if u != w and not (a[w] >> u & 1)]
    order = common + others
    b = induced(a, order)
    page = induced(a, common)
    demands = tuple(relabel(q, order) for q in maximal(a) if not q >> w & 1)
    edges, red, good = colour_data(b)
    choices = [0] * (1 << c)
    for s, row in legal_spokes(b, demands, edges, red, good):
        choices[s & ((1 << c) - 1)] |= row
    original = tuple(cliques(a, 2))
    boundary = [original.index(sum(1 << order[j] for j in bits(e))) for e in edges]
    shared = [edges.index(e) for e in cliques(page, 2)]
    spokes = [original.index((1 << w) | (1 << u)) for u in common]
    groups = defaultdict(list)
    for idx, pattern in enumerate(states):
        groups[relabel(pattern, boundary)].append((idx, relabel(pattern, spokes)))
    ignore, out = 0, []
    for pattern, data in groups.items():
        own = tuple(s for s, row in enumerate(choices) if row >> pattern & 1)
        if not own:
            # Empty-list states need not transfer to the opposite end.
            ignore |= sum(1 << i for i, _ in data)
            continue
        key, transforms = maps(page, relabel(pattern, shared))
        forms = {
            (sum(1 << tr[s] for s in own), tuple((i, 1 << tr[t]) for i, t in data))
            for tr in transforms
        }
        out.append((key, tuple(sorted(forms))))
    return ignore, tuple(out)


def filter_states(links, alive):
    # X is the fixed list of choices at the missing end; Y the projections
    # at the other end in still-live states with this same boundary.
    boxes = defaultdict(set)
    for a, mask in alive.items():
        for _, groups in links[a]:
            for key, forms in groups:
                for x, data in forms:
                    y = sum(p for i, p in data if mask >> i & 1)
                    if y:
                        boxes[key].add((x, y))

    @lru_cache(None)
    def allowed(key, x, y):
        out = 0
        for other, target in boxes[key]:
            if other & y == other and x & target == x:
                out |= other
        return out

    new = {}
    for a, mask in alive.items():
        keep = mask
        for ignore, groups in links[a]:
            seen = 0
            for key, forms in groups:
                # Any one normalisation here suffices: the other end uses all.
                x, data = forms[0]
                y = sum(p for i, p in data if mask >> i & 1)
                if y:
                    possible = allowed(key, x, y)
                    seen |= sum(1 << i for i, p in data if p & possible)
            # Deleting just this spoke guarantees some two-sided state.
            if not seen & mask:
                keep = 0
                break
            keep &= ignore | seen
        if keep:
            new[a] = keep
    return new


def enumerate_links():
    links, alive = {}, {}
    for n in range(3, 14):
        cap = n * (n - 1) // 2 if n <= 8 else 13
        graphs.cache_clear()
        candidates = graphs(n, cap, 2)
        count = size = 0
        for a in sorted(candidates):
            states = failed(a)
            if not states:
                continue
            require(n >= 8, "small obstruction")
            count += 1
            size += len(states)
            alive[a] = (1 << len(states)) - 1
            links[a] = tuple(root_blocks(a, states, w) for w in range(n))
        print("degree", n, "graphs", len(candidates), "failed", count, "states", size, flush=True)
    return links, alive


def conclusion(alive):
    results = Counter()
    for a in alive:
        d = tuple(x.bit_count() for x in a)
        e = sum(d) // 2
        triangles = tuple(cliques(a, 3))
        pattern = tuple(sorted(tuple(sorted(d[i] for i in bits(t))) for t in triangles))
        results[len(a), e, pattern] += 1
        if len(triangles) > 1:
            require(pattern == ((3, 4, 4), (3, 4, 4)), "multi-triangle shape")
            require((triangles[0] & triangles[1]).bit_count() == 2, "wrong intersection")
            require(all(d[i] == 4 for i in bits(triangles[0] & triangles[1])), "wrong degrees")
        else:
            require(not pattern or pattern == ((3, 3, 4),), "one-triangle shape")
            require(2 * e <= 3 * len(a), "positive contribution")
    for key in sorted(results):
        print(key, results[key])
    return results


def equality_rounds(links, initial):
    # Start afresh under the equality condition forced by incidence rank.
    live = {a: m for a, m in initial.items() if len(a) == 8 and sum(x.bit_count() for x in a) == 24}
    for expected in [(14, 163), (2, 87), (1, 12), (0, 0)]:
        counts = len(live), sum(m.bit_count() for m in live.values())
        print("equality", *counts)
        require(counts == expected, "equality counts")
        yield live
        live = filter_states(links, live)
    require(not live, "a possible equality case remains")


def main():
    links, initial = enumerate_links()
    alive = initial
    while True:
        print("round", len(alive), sum(m.bit_count() for m in alive.values()), flush=True)
        changed = filter_states(links, alive)
        if changed == alive:
            break
        alive = changed
    conclusion(alive)
    for _ in equality_rounds(links, initial):
        pass
    print("Link test passed.")


if __name__ == "__main__":
    main()
