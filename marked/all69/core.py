"""Prove the first reduction of the general order-69 calculation.
Only the two mark lemmas, ANCHORS and the previous local results are assumed here.
"""

import gc
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hosts, reserves, boundary, critical, degrees, families, quartets
from bindings import report, require


def reduce_to_triangle_free_links():
    rows = hosts.both()
    report("Host census complete", len(rows))
    data = reserves.detailed(rows)
    del rows
    gc.collect()
    data, catalogue = boundary.check_eight(data)
    gc.collect()
    data = critical.closure(data)
    data = critical.third(data)
    data, M = degrees.masks_at_eight(data, catalogue)
    gc.collect()
    data, permissions = families.initial(data, M)
    X = degrees.initial_exact(data, permissions, M, catalogue)
    del permissions, M
    gc.collect()
    result = quartets.eliminate(data, X, catalogue)
    require(len(result) == 2505, "final links")
    report("Support of the positive family is K4-free", len(result))
    return result


if __name__ == "__main__":
    reduce_to_triangle_free_links()
