"""Run part of PAIRS.md in a fresh process. See REPLAY.md for coverage.

The reference check.py is unchanged. The two small tables below are
interfaces between parts. They are checked anew by 'profiles' and 'narrow'.
Running only 'core' is a conditional replay of Section 5.
"""
import argparse
from itertools import islice
from pathlib import Path
import sys
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cores import TOTALS, binary, cores, seven
from endpoints import CASES, CYCLE, level_ten, sites
from marks import require
from profiles import eight, placements, states
from window import narrow


# (c, a, b, z, p, marks). Each element of marks is a two-bit vertex mask.
# These lists need only contain all the survivors from the preceding section.
FULL = {
    "433": (
        (2, 5, 5, 0, 6, (5, 10, 48, 129, 258, 528, 1536)),
        (2, 5, 5, 2, 5, (5, 10, 48, 129, 258, 4112, 12288)),
        (2, 5, 5, 4, 4, (5, 10, 129, 258, 12288, 20480, 40960)),
        (3, 4, 4, 1, 6, (9, 18, 36, 129, 258, 516, 2056)),
    ),
    "442": (
        (3, 4, 4, 1, 6, (3, 12, 48, 132, 272, 768, 2056)),
        (4, 3, 3, 0, 6, (3, 20, 40, 132, 192, 264, 544)),
        (4, 3, 3, 0, 6, (3, 20, 96, 132, 264, 288, 528)),
        (4, 3, 3, 0, 6, (3, 20, 96, 136, 144, 288, 768)),
        (4, 3, 3, 0, 6, (3, 20, 96, 136, 160, 272, 768)),
        (4, 3, 3, 1, 6, (3, 20, 96, 132, 288, 768, 1040)),
        (4, 3, 3, 2, 6, (3, 20, 40, 132, 264, 1040, 2304)),
    ),
}
PAIRS = {"442": FULL["442"][1:5]}
SHAPES = (CYCLE,) + CASES


def profiles(g, i, count):
    # All refinements of a state remain together. placements() starts
    # a new memo table on every call. Repeated work is harmless here.
    blocks = islice(states(g), i, None, count)
    tests, sent, distinct, hard, rows = placements(sites(g), blocks)
    allowed = set(FULL.get(g, ()))
    require(rows <= allowed, ("new full profile", g, rows - allowed))
    if count == 1:
        require(rows == allowed, ("unexpected full profile list", g))
    print("profiles", g, i, "of", count, "size tests", tests, "detailed", sent,
          "distinct", distinct, "difficult", hard, "full", len(rows), flush=True)
    for k in sorted(rows):
        print("  full profile", g, k, flush=True)


def narrow_check():
    for g in SHAPES:
        rows = narrow(g, FULL.get(g, ()))
        require(set(rows) == set(PAIRS.get(g, ())), ("isolated edges", g, rows))
        print("narrow", g, "isolated edge profiles", len(rows), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parts = parser.add_subparsers(dest="part", required=True)
    parts.add_parser("base", help="endpoint checks, level eight, seven-vertex links")
    p = parts.add_parser("profiles", help="size tests and placements for one shape")
    p.add_argument("shape", choices=SHAPES)
    p.add_argument("index", type=int, nargs="?", default=0)
    p.add_argument("parts", type=int, nargs="?", default=1)
    parts.add_parser("narrow", help="from eleven full profiles to four ordinary pairs")
    p = parts.add_parser("core", help="conditional on the four ordinary-pair profiles")
    p.add_argument("shape", choices=tuple(TOTALS))
    args = parser.parse_args()
    t = perf_counter()
    if args.part == "base":
        level_ten()
        eight()
        seven()
    elif args.part == "profiles":
        if not 0 <= args.index < args.parts:
            parser.error("require 0 <= index < parts")
        profiles(args.shape, args.index, args.parts)
    elif args.part == "narrow":
        narrow_check()
    else:
        if sys.byteorder != "little":
            parser.error("the record file requires little-endian byte order")
        if not binary().is_file():
            parser.error("compile close.cpp first")
        cores(args.shape, PAIRS.get(args.shape, ()), binary())
    print("Part passed", *sys.argv[1:], "in", round(perf_counter() - t, 1),
          "seconds. Partial replay only.")


if __name__ == "__main__":
    main()
