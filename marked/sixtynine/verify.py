"""Recreate the order-69 calculation. Do not pass -I (local imports)."""

import argparse
from pathlib import Path
import sys
from catalogue import generate
from census import initial, report, require
from charges import prepare, read_prices, verify
from four_high import four
from network import build
from products import products
from slots import inventory, restrictions, simplify

HERE = Path(__file__).resolve().parent
LIB = HERE / ("compatible.dll" if sys.platform == "win32" else "compatible.so")


def enumerate_data(path):
    four()
    G = build(initial())
    require(
        len(G.index) == 1828 and len(G.info) == 4937 and sum(map(len, G.mates)) == 645054,
        "network size",
    )
    choices = generate(G)
    require(sum(map(len, choices.values())) == 9265, "alternative count")
    cover = restrictions(choices)
    require(len(cover) == 967 and sum(map(len, cover.values())) == 710, "colour restrictions")
    tests = products(G, path)
    need = (len(tests), sum(map(bool, tests.values())), sum(map(len, tests.values())))
    report("Products", *need)
    require(need == (6282, 829, 2047), "product counts")
    states = inventory(G, choices, cover, tests)
    require(len(states) == 7699, "split count")
    rows = simplify(states)
    require(len(rows) == 7642, "stable rows")
    data = prepare(rows)
    require(tuple(map(len, data)) == (1218, 2734), "final sizes")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", type=Path, default=LIB)
    parser.add_argument("--prices", type=Path, default=HERE / "prices.txt")
    parser.add_argument("--search", type=Path, help="also find and check new prices (SciPy)")
    args = parser.parse_args()
    require(args.library.is_file(), "compile compatible.c first")
    certificate = read_prices(args.prices)
    data = enumerate_data(args.library)
    verify(data, *certificate)
    if args.prices.resolve() == HERE / "prices.txt":
        from controls69 import reject

        reject(data, *certificate)
    if args.search:
        from regenerate import save

        require(args.search.resolve() != args.prices.resolve(), "use a separate output")
        save(data, args.search)
        verify(data, *read_prices(args.search))
    report("PASS")


if __name__ == "__main__":
    main()
