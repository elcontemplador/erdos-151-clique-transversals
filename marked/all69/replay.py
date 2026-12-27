"""Replay the general order-69 calculation. See README.md for the two C libraries."""

from pathlib import Path
import argparse
import gc
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bindings import HERE, report, require
import anchors
import bridge
from controls import controls
from controls69 import local, synthetic, reject
from eight import roots
from core import reduce_to_triangle_free_links
import sublink
from catalogue import generate
from slots import restrictions
from charges import read_prices, verify
from fourpages import comparisons, assemble
from four_high import four

LIB = HERE / ("compatible.dll" if sys.platform == "win32" else "compatible.so")


def second(rows, library):
    graph = sublink.build(rows)
    choices = generate(graph)
    require(sum(map(len, choices.values())) == 10463, "conditional lists")
    cover = restrictions(choices)
    require((len(cover), sum(map(len, cover.values()))) == (689, 469), "colour restrictions")
    tests = comparisons(graph, choices, library)
    return assemble(graph, choices, cover, tests)


def small(library):
    anchors.excess_ten()
    anchors.simultaneous()
    anchors.colours()
    anchors.larger_excess()
    roots()
    four()
    controls()
    local()
    synthetic(str(library.resolve()))
    report("Anchor and small checks complete")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--library", type=Path, default=LIB, help="shared library from compatible.c"
    )
    parser.add_argument(
        "--stage",
        choices=("small", "support", "finish", "all"),
        default="all",
        help="finish alone uses the supplied link list as input",
    )
    parser.add_argument("--prices", type=Path, default=HERE / "prices.txt")
    parser.add_argument("--search", type=Path, help="also search for prices using SciPy")
    args = parser.parse_args()
    if args.stage != "support":
        require(args.library.is_file(), "compile compatible.c first")
    if args.search and args.stage not in ("finish", "all"):
        parser.error("--search requires finish or all")
    if args.stage in ("small", "all"):
        small(args.library)
        if args.stage == "small":
            report("PASS small checks")
            return
    if args.stage == "finish":
        rows = bridge.read_links()
    else:
        rows = reduce_to_triangle_free_links()
        bridge.compare(rows)
        if args.stage == "support":
            report("PASS support calculation")
            return
    gc.collect()
    certificate = read_prices(args.prices)
    data = second(rows, args.library)
    margin = verify(data, *certificate)
    if args.prices.resolve() == HERE / "prices.txt":
        require((certificate[0], len(certificate[1]), margin) == (25600, 324, 44), "price summary")
        reject(data, *certificate)
    if args.search:
        from regenerate import save

        require(not args.search.exists(), "use a fresh output path")
        save(data, args.search)
        verify(data, *read_prices(args.search))
    report("PASS general order 69" if args.stage == "all" else "PASS finish assuming the link list")


if __name__ == "__main__":
    main()
