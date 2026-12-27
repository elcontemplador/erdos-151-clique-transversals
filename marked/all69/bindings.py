"""Shared interface to links.c and the earlier proofs.

All graphs are tuples of adjacency masks on 0,...,n-1.
An unordered edge is encoded as the mask of its two ends.
The edges are numbered in increasing lexicographic order (smaller end first).
"""

from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations as choose, permutations, product
from functools import reduce, lru_cache
from operator import or_
import ctypes as C
import sys
import os

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sixtynine"))
from census import (
    require,
    report,
    edges,
    bits,
    size,
    robust,
    induced,
    representative,
    successful,
)
from links13 import complete, maximal, relabel

# Shared interface for the proof programs.
__all__ = [
    "Counter",
    "HERE",
    "bits",
    "children",
    "choose",
    "complete",
    "defaultdict",
    "demands",
    "describe",
    "edges",
    "fails",
    "fam",
    "has_triangle",
    "induced",
    "lib",
    "lru_cache",
    "maximal",
    "np",
    "or_",
    "permutations",
    "product",
    "projections",
    "reduce",
    "relabel",
    "report",
    "representative",
    "require",
    "robust",
    "size",
    "succeeds",
    "successful",
    "tensor",
    "u",
]


def has_triangle(a):
    return any(a[i] & a[j] for i, u in enumerate(a) for j in bits(u))


def describe(live):
    return (
        len(live),
        sum(has_triangle(L) for s, L, A in live),
        sum(has_triangle(A) for s, L, A in live),
        sum(2 * size(A) >= 3 * len(A) for s, L, A in live),
    )


def demands(L, A):
    return tuple(sorted(q for q in maximal(L) if complete(A, q)))


# Production calls only use link orders up to 12.
u = C.c_uint16
w = C.c_uint64
P = C.POINTER(u)
W = C.POINTER(w)
I = C.c_int
dll = "links.dll" if os.name == "nt" else "links.so"
lib = C.CDLL(str(Path(os.environ.get("ERDOS151_LINKS", HERE / dll)).resolve()))
lib.succeeds69.argtypes = [P, I, I, P, I]
lib.children69.argtypes = [P, I, I, I, I, I, P]
lib.adversary.argtypes = [I, P, P]
lib.adversary.restype = w
lib.failures.argtypes = [I, P, I, P, w, W]
lib.failures.restype = w
lib.groups.argtypes = [I, P, I, P, I, C.c_void_p, C.c_void_p]
lib.groups.restype = I
lib.cases.argtypes = [I, P, I, P, I, W, w, W]
lib.cases.restype = w

children = (u * 4096)()
words = (w * 1048576)()


def succeeds(L, s, A=None, test=3):
    R = u * len(L)
    return lib.succeeds69(R(*L), len(L), s, R(*A) if A else None, test)


def fails(A, B):
    k = lib.failures(len(A), (u * len(A))(*A), len(B), (u * len(B))(*B), len(words), words)
    require(k <= len(words), ("failure count", k, A, B))
    return tuple(words[:k])


def projections(A, B, Y):
    na = len(A)
    nb = len(B)
    y = np.ascontiguousarray(Y, dtype=np.uint64)
    g = np.empty((na, len(Y), 3), dtype=np.uint64)
    r = lib.groups(na, (u * na)(*A), nb, (u * nb)(*B), len(Y), y.ctypes.data, g.ctypes.data)
    require(r >= 0, ("projection", A, B, r))
    return r, g


def tensor(A, B, Y):
    return projections(A, B, Y)[1]


def fam(A, B, Y):
    """All subfamilies covering the spokes with a critical boundary per demand."""
    n = len(A)
    b = len(B)
    f = len(Y)
    T = words
    args = n, (u * n)(*A), b, (u * b)(*B), f, (w * f)(*Y)
    d = lib.cases(*args, len(T), T)
    if d > len(T):
        if d >= 35000000:
            raise ArithmeticError(d)
        T = (w * d)()
        if lib.cases(*args, d, T) != d:
            raise ArithmeticError("resize")
    t = 0
    while t < d:
        flag = T[t]
        count = flag >> 32
        positions = tuple(bits(flag & 0xFFFFFFFF))
        Q = tuple(B[j] for j in positions)
        res = tuple(
            (Y[k & 0xFFFFFFFF] & 0xFFFFFFFF) | (relabel(k >> 32, positions) << 32)
            for k in T[t + 1 : t + 1 + count]
        )
        yield Q, res
        t += count + 1
    require(t == d, "unpacking exact families")
