"""Verify the Ramsey lower bound R(3,15) >= 74 used at order 73.

M. Kolodyazhny, 2016, graph 3-15-73-1 in the Ramsey Graph Repository.
Input in original graph6 order from
https://www.ramseygraphs.org/api/graph/3-15-73-1.json .
Python 3.10+ standard library. No data downloads needed.
"""

GRAPH = "~?@HIR??ODc??GOF_AGCE???c????AE@?P????A?P_GG_U_?zOG?UC?L_?_?C??@?h@N@C?H?BW?_???L?W@OAABGP__O_]??_??C?Ob_c?O_OaGDSAO?q?CjVCa@?P??\\?C_?Ok?D?QCpDP?BG?A?`P?A?IaI@?D_[Gc`C@Gg_?TO@C_?_G?\\CcC??AgCa?GO?IODC??Q@AB_?CG?S?OD?AOA??O_?@_cAOsCO?AaAGD?M?ACo??c`?A?UGK_P??@GHS{C??SgA?AGDE??a?GA??OK_[??Ca?i?GoaK???o_GP_A?_s?_@_o_Ca`S?SG?`KA`??GCT?@O??IHCWGA?cCD?QG?_O@@?@AQ@OO{CAA?_?DH?O?_A@?A??_C~??Go_?@@GO_aOA`GA@H?CK?`@{h?EO??_?CQ?G`CGQ??I`CAkB?G?@@_?@W"


def read73(word):
    if len(word) != 442 or word[:4] != "~?@H":
        raise ValueError("expected extended graph6 header for 73 vertices")
    chunks = [ord(c) - 63 for c in word[4:]]
    if any(n < 0 or n >= 64 for n in chunks):
        raise ValueError("bad graph6 alphabet")
    bits = iter((n >> j) & 1 for n in chunks for j in range(5, -1, -1))
    nb = [0] * 73
    for v in range(73):
        for u in range(v):
            if next(bits):
                nb[u] |= 1 << v
                nb[v] |= 1 << u
    if next(bits, None) is not None:
        raise ValueError("expected exactly 2628 bits")
    return nb


def count_large(nb):
    # At every node, available vertices miss every vertex already selected.
    # No vertex of a skipped or completed branch can be taken later.
    result = [0, 0]

    def visit(available, need):
        if not need:
            result[0] += 1
            result[1] += available.bit_count()
            return
        while available.bit_count() >= need:
            b = available & -available
            available -= b
            visit(available & ~nb[b.bit_length() - 1], need - 1)

    visit((1 << len(nb)) - 1, 14)
    return tuple(result)


def verify():
    nb = read73(GRAPH)
    degrees = [row.bit_count() for row in nb]
    if (sum(degrees), min(degrees), max(degrees)) != (972, 12, 14):
        raise ValueError("wrong degree statistics")
    for v, row in enumerate(nb):
        for u in range(v):
            if row >> u & 1 and nb[u] & row:
                raise ValueError("triangle")
    i14, i15 = count_large(nb)
    if i14 == 0 or i15 != 0:
        raise ValueError("wrong independence number")
    print("n=73, m=486, triangles=0, independent 14-sets:", i14,
          "independent 15-sets:", i15)


if __name__ == "__main__":
    verify()
