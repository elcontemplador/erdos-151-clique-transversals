"""Interchange between the two independent link calculations.

One line per surviving row. Fields are s, h, then h adjacency masks for
the host and h for the surviving link. The other labels are forgotten.
"""

from pathlib import Path
import hashlib
from bindings import HERE, require, report, has_triangle

SOURCE = HERE / "links.txt"


def encode(rows):
    return "".join(" ".join(map(str, (s, len(L), *L, *A))) + "\n" for s, L, A in sorted(rows))


def read_links(path: Path = SOURCE):
    lines = path.read_text("ascii")
    rows = []
    for line in lines.splitlines():
        s, h, *a = map(int, line.split())
        require(s in (0, 1) and 8 <= h <= 12 and len(a) == 2 * h, "dimensions")
        L, A = tuple(a[:h]), tuple(a[h:])
        for graph in (L, A):
            for i, x in enumerate(graph):
                require(0 <= x < 1 << h and not x >> i & 1, "adjacency mask")
                require(all(x >> j & 1 == v >> i & 1 for j, v in enumerate(graph)), "symmetry")
        require(all(not x & ~y for x, y in zip(A, L)) and not has_triangle(A), "sublink")
        rows.append((s, L, A))
    require(len(rows) == len(set(rows)) == 2505 and encode(rows) == lines, "link format")
    summary = hashlib.sha256(lines.encode("ascii")).hexdigest()
    report("Intermediate rows (LF)", len(rows), summary)
    require(
        summary == "fe68fc092b1dd79691edf88557052b342730d2e2a8e91d8ec42bb1884d679dce", "link digest"
    )
    return rows


def compare(fresh):
    require(sorted(fresh) == read_links(), "intermediate file differs")
    report("All reproduced links agree")
