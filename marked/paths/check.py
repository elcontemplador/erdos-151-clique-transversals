"""Run the marked path lemma checks with no precomputed records."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cores import TOTALS, binary, cores, seven
from endpoints import level_ten
from profiles import eight, ten


def main():
    program = binary()
    if sys.byteorder != "little":
        raise RuntimeError("The record file requires little-endian byte order.")
    if not program.is_file():
        raise FileNotFoundError(f"Compile close.cpp first to {program}")
    level_ten()
    eight()
    seven()
    masks = ten()
    for g in TOTALS:
        cores(g, masks[g], program)
    print("All marked path checks passed.", flush=True)


if __name__ == "__main__":
    main()
