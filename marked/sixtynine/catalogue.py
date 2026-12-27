"""Conditional choices of the neighbours of every nonnegative link."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product
from census import bits, report, size, triples
from network import cost, over
from stars import check


def relevant(z):
    return 2 * size(z[2]) >= 3 * len(z[2])


def masks(graph, z):
    # x marks the neighbours with degree eight.
    slots = []
    for a in graph.index[z]:
        group = defaultdict(list)
        for b in graph.mates[a]:
            group[graph.info[b][1] == 8].append(cost(graph.info[a], graph.info[b]))
        slots.append([(flag, tuple(map(min, zip(*values)))) for flag, values in group.items()])
    for choice in product(*slots):
        x = sum(1 << j for j, (low, _) in enumerate(choice) if low)
        if over(z, [v for _, v in choice]):
            continue
        if check(z[2], x):
            yield x


def boxes(graph, z):
    # At every position group options by the three reserve scores alone.
    scores = []
    types = []
    for a in graph.index[z]:
        by = defaultdict(set)
        for b in graph.mates[a]:
            by[cost(graph.info[a], graph.info[b])[:3]].add(b)
        scores.append(tuple(sorted(by)))
        types.append(tuple(frozenset(by[v]) for v in scores[-1]))
    start = tuple((1 << len(q)) - 1 for q in scores)
    tests = []
    for T, goal in triples(z[1], z[0]):
        for order in permutations(T):
            rule = []
            for j, i in enumerate(order):
                group = defaultdict(int)
                for k, v in enumerate(scores[i]):
                    group[v[j]] |= 1 << k
                rule.append((i, tuple(sorted(group.items(), reverse=True))))
            if sum(row[0][0] for i, row in rule) >= goal:
                tests.append((rule, goal))

    @lru_cache(None)
    def visit(state):
        conflicts = []
        for rule, target in tests:
            value = 0
            branches = []
            for i, parts in rule:
                for v, m in parts:
                    if state[i] & m:
                        value += v
                        if state[i] & ~m:
                            branches.append((i, m))
                        break
            if value >= target:
                # Any admissible assignment must use a lower score somewhere.
                if not branches:
                    return ()
                if len(branches) == 1:
                    i, m = branches[0]
                    return visit(state[:i] + (state[i] & ~m,) + state[i + 1 :])
                conflicts.append(branches)
        if not conflicts:
            return (state,)
        freq = Counter(pair for group in conflicts for pair in group)
        choose = max(conflicts, key=lambda g: (-len(g), sum(freq[p] for p in g)))
        candidates = set()
        for i, m in choose:
            candidates.update(visit(state[:i] + (state[i] & ~m,) + state[i + 1 :]))
        keep = []
        for row in sorted(candidates, key=lambda v: -sum(map(int.bit_count, v))):
            if not any(all((m & ~q) == 0 for m, q in zip(row, r)) for r in keep):
                keep.append(row)
        return tuple(keep)

    result = visit(start)
    visit.cache_clear()
    for box in result:
        yield tuple(frozenset().union(*(row[k] for k in bits(m))) for m, row in zip(box, types))


def alternatives(graph, z):
    if not relevant(z):
        yield -1, tuple(graph.mates[a] for a in graph.index[z])
        return
    valid = list(masks(graph, z))
    if not valid:
        return
    seen = set()
    for box in boxes(graph, z):
        options = tuple(
            tuple(frozenset(b for b in S if (graph.info[b][1] == 8) == k) for k in (0, 1))
            for S in box
        )
        for x in valid:
            row = tuple(t[(x >> i) & 1] for i, t in enumerate(options))
            if all(row) and (x, row) not in seen:
                seen.add((x, row))
                yield x, row


def generate(graph):
    result = {}
    count = 0
    for z in graph.index:
        result[z] = tuple(alternatives(graph, z))
        if relevant(z):
            count += 1
            if count % 10 == 0:
                report("Conditional catalogues", count)
    report("Options", len(result), count, sum(map(len, result.values())))
    return result
