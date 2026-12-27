"""Cartesian products at four common neighbours of an edge."""

from collections import defaultdict
from ctypes import CDLL, c_uint32 as U32, POINTER
from functools import lru_cache
from itertools import permutations
from pathlib import Path
from census import basic, bits, induced, projection, report, require, size
from stars import W, X, patterns, relabel


def vector(seq):
    v = tuple(seq)
    require(not v or 0 <= min(v) <= max(v) < 2**32, "unsigned array")
    return (U32 * len(v))(*v)


def library(path):
    dll = CDLL(str(Path(path).resolve()))
    f = dll.compatible
    ptr = POINTER(U32)
    f.argtypes = [U32] * 3 + [ptr] * 5 + [U32, ptr, U32]
    f.restype = U32
    return f


# The four common neighbours come first. Ordering edges by first, then
# second endpoint groups all edges incident to one of them into a row.
@lru_cache(350)
def table(A, i):
    v = tuple(bits(A[i]))
    other = tuple(bits(((1 << len(A)) - 1) ^ A[i] ^ (1 << i)))
    g = induced(A, v + other)
    require(len(v) == 4 and size(g) <= 16, "boundary width")
    span = []
    start = 0
    for j in v:
        q = A[j].bit_count() - 1
        span.append((start, q))
        start += q
    require(start <= size(g), "disjoint rows")
    P = projection(g, 4)
    cross = [sum(1 << j for j in range(16) if i & j and i | j != 15) for i in range(16)]
    live = []
    blocks = []
    for s in range(1 << size(g)):
        t = 0
        mask = 65535
        for j, r in enumerate(P):
            if (r >> s) & 1:
                t |= 1 << j
                mask &= cross[j]
        live.append(t)
        blocks.append(mask)
    return tuple(span), tuple(live), vector(live), vector(blocks)


@lru_cache(120000)
def move(m, order):
    return sum(1 << relabel(t, order) for t in bits(m))


@lru_cache(150)
def right_table(B, j, perm):
    v, live, _, _ = table(B, j)
    rev = tuple(perm.index(i) for i in range(4))
    return tuple(v[k] for k in perm), vector(move(m, rev) for m in live)


@lru_cache(None)
def caps(degrees, x):
    val = [basic(p, p, 8 if x >> i & 1 else 9) for i, p in enumerate(degrees)]
    bound = [[20] * 3 for _ in range(4)]
    for i, j, k in permutations(range(4), 3):
        a, b, c = val[i][0], val[j][1], val[k][2]
        if a + b + c >= 21:
            return None
        bound[i][0] = min(bound[i][0], 20 - b - c)
        bound[j][1] = min(bound[j][1], 20 - a - c)
        bound[k][2] = min(bound[k][2], 20 - a - b)
    return tuple(map(tuple, bound))


def fits(values, limits):
    return all(a <= b for a, b in zip(values, limits))


@lru_cache(3200)
def minimal(subset, width):
    # For each possible initial row retain inclusion-minimal families
    # containing that row, in the form of changes by XOR.
    allowed = frozenset().union(*(patterns(C, a, b) for C, a, b in subset))
    out = [[] for _ in range(1 << width)]
    for t in sorted(allowed, key=len):
        u = frozenset(t)
        for k in t:
            if not any(w <= u for w in out[k]):
                out[k].append(u)
    return tuple(
        tuple(tuple(k ^ j for j in sorted(s)) for s in group) for k, group in enumerate(out)
    )


class Pages:
    def __init__(self, G):
        ids = defaultdict(set)
        self.roots = defaultdict(set)
        self.adj = defaultdict(set)
        for z, row in G.index.items():
            C = z[2]
            for a, k in enumerate(row):
                ids[C, a].add(k)
                self.roots[k].add((C, a))
                for b in bits(C[a]):
                    self.adj[k].add((row[b], C, a, b))
        self.opp = {key: frozenset().union(*(G.mates[k] for k in s)) for key, s in ids.items()}
        self.info = G.info
        self.labels = {0: 0}
        self.data = [None]

    @lru_cache(12000)
    def candidates(self, L, R, low, mode):
        # The two positions at the common vertex have to be adjacent.
        opts = set()
        for u in L:
            if (self.info[u][1] == 8) != low:
                continue
            for v, C, a, b in self.adj[u]:
                if v not in R:
                    continue
                if low and mode & 1 and C != W:
                    continue
                if not low and mode & 2 and len(C) == 9 and size(C) <= 12:
                    continue
                opts.add((self.info[u][4:7], self.info[v][4:7], C, a, b))
        return opts

    @lru_cache(150000)
    def line(self, L, R, low, mode, h, k):
        subset = set()
        for f, g, C, a, b in self.candidates(L, R, low, mode):
            if not (fits(f, h) and fits(g, k)):
                continue
            width = C[a].bit_count() + C[b].bit_count() - 2
            # A zero permits the fixed starting row, a safe relaxation.
            if len(C) > 9 or (not low and width > 4):
                return 0
            subset.add((C, a, b))
        if not subset:
            return -1
        key = frozenset(subset)
        if key not in self.labels:
            self.labels[key] = len(self.data)
            self.data.append(minimal(key, width))
        return self.labels[key]

    def tasks(self, A, i, B, j, perm, modes, done):
        u = tuple(bits(A[i]))
        t = tuple(bits(B[j]))
        w = tuple(t[r] for r in perm)
        L = tuple(A[y].bit_count() for y in u)
        R = tuple(B[y].bit_count() for y in w)
        pairs = tuple((self.opp[A, y], self.opp[B, z]) for y, z in zip(u, w))
        for mode in modes:
            for x in range(16):
                answer = (mode, x.bit_count())
                if answer in done:
                    continue
                left = caps(L, x)
                right = caps(R, x)
                if not left or not right:
                    continue
                job = []
                for pos, (l, r) in enumerate(pairs):
                    low = (x >> pos) & 1
                    m = mode & (1 if low else 2)
                    y = self.line(l, r, low, m, left[pos], right[pos])
                    if y < 0:
                        break
                    job.append(y)
                else:
                    yield tuple(job), answer

    @lru_cache(11000)
    def encode(self, span, label):
        a, b, c, d = span

        def pack(x):
            return ((x % (1 << b)) << (16 + a)) | ((x >> b) << c)

        rows = self.data[label]
        require(len(rows) == 1 << (b + d), "row width")
        return tuple(tuple(tuple(pack(x) for x in dif) for dif in row) for row in rows)

    @lru_cache(120)
    def serialize(self, spans, jobs):
        pool = [0]

        def store(seq):
            i = len(pool)
            pool.extend(seq)
            return i

        @lru_cache(None)
        def slot(j, idx):
            if not idx:
                return 0
            pos = []
            for row in self.encode(spans[j], idx):
                offsets = [store((len(d),) + d) for d in row]
                pos.append(store([len(offsets)] + offsets))
            return store(pos)

        commands = vector(slot(j, idx) for job in jobs for j, idx in enumerate(job))
        return vector(x for r in spans for x in r), vector(pool), commands

    def compare(self, check, A, i, B, j):
        left, _, live, block = table(A, i)
        modes = range(4) if A == X and i == 8 else range(1)
        done = set()
        for perm in permutations(range(4)):
            todo = defaultdict(set)
            for key, answer in self.tasks(A, i, B, j, perm, modes, done):
                todo[key].add(answer)
            if not todo:
                continue
            right, col = right_table(B, j, perm)
            specs = tuple(a + b for a, b in zip(left, right))
            keys = tuple(todo)
            for s in range(0, len(keys), 32):
                jobs = keys[s : s + 32]
                spans, pool, cmd = self.serialize(specs, jobs)
                mask = (1 << len(jobs)) - 1
                found = check(
                    4, len(live), len(col), spans, live, block, col, pool, len(jobs), cmd, mask
                )
                for k in bits(found):
                    done.update(todo[jobs[k]])
        return frozenset(done)


def products(G, path, select=None):
    check = library(path)
    page = Pages(G)
    anchors = sorted(
        (A, i) for A, i in page.opp if 2 * size(A) >= 3 * len(A) and A[i].bit_count() == 4
    )
    anchors.sort(key=lambda t: (t != (X, 8), len(t[0])))
    if select is not None:
        anchors = anchors[select]
    result = {}
    tot = 0
    for cnt, (A, i) in enumerate(anchors, 1):
        possible = set().union(*(page.roots[j] for j in page.opp[A, i]))
        for k, (B, j) in enumerate(sorted(possible)):
            result[A, i, B, j] = page.compare(check, A, i, B, j)
            tot += len(result[A, i, B, j])
            if cnt == 1 and (k + 1) % 100 == 0:
                report("Opposite links", k + 1, tot)
        if cnt <= 3 or cnt % 10 == 0 or cnt == len(anchors):
            report("Roots", cnt, len(result), tot, len(page.data))
    for f in (page.encode, page.serialize, page.candidates, page.line, minimal):
        f.cache_clear()
    return result
