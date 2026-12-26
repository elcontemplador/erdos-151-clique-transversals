"""Five Ramsey lower bounds used only in the application, Python 3.10+.

Input graphs from the Ramsey Graph Repository, original graph6 order.
See CREDIT.md for sources and discoverers. No networking or solver required.
"""

EXOO_39 = "fhcKIC`DK@GBH@C_`HK@GOCcc@Gc@GQOc_P@D?KGCOOoG_`OG_hA`@?oGOSI@AA`GCKACSGGDHC@OG_aOGCSGcA_D_C_SOIGA_PC_???AaAaADABGCOAgH@COT?O_"
EXOO_46 = "m`WQA_C`CsA?EK?CSoO`?PA?LCQ?A`D_A?AK?CC?G?bGAc??_S?WI??__?]GAQ_GATM?H???IdCEW?HDI?o?HCAXAGZ?e_?`AGwOA?Dg?m??`eQ?`?_OcQG?kI??Cp??D_CAPIsP?AeE??OK@DA@GHECQAoH?C?AOA`C@p?Q?`_OH?"
KOL_52 = "s?AEa_?y???FEI?CY@?F?QIR?_?KGOLO@?B?DE@@@@Ca?`g?_?CCAPADwk_??C_WiO?wtG@@?P?CcICBODKGCo_AQA?KLOBwI_C??aQ?w?AADI?G?GG?B`co??AILAK?CGcg?AK@H?SOWaC???_Q@aQc?E_g@A?mC?`??BQ@OA?_J_EOGO@qG?CKAAOOD?Oxo_?IG_PAI`_G?E@?oAA_II??EB?@yG"
NAGDA = "{?@KIchdISchChAC_dGCh?Ac?dG?dG?Qe?ChO?dH?ASq?ChQ?ChGOASaO?dGO?Ch?O?QcAO?dG?O?dGH??Qc?Q?Ch?AO?dK?G?ASg?Q?ChG?Q?Chc?H?ASh?AO?dH??Q?ChC_@G?QcG?AO?dG??AO?dGC_@G?Qc?G?Q?Ch?O?A??dG?c?H?AS_@G?Q?Ch{?H?AO?cO?c?H?ASCGH?AO?dKh??A??ChQ?C_@G?QED?????QdHs?H?AO?_GQ?C_@G?Q_C_@G?Q?EgHOAO?c?HQC?H?AO?c?FiSh?AO?c?G"
KOLODYAZHNY = "~?@AARB?Q?EC?_?F@B?CEO@?_???OSEH?O??O@AWO??HOQ_?ZO?`]COL?@ACG??H?O?KBU?@?I???wO?K?IPYBABOO_OW?U??a?@?GOF_?OO_GA`_{?OGr??hV?a@AhGCSGb_w?k?C?V_`SX?EG??__O_A?AgAH?g?CGw`??H_o_WOE?_@?@?]Ca??OQGF???O_AOE????@aJg?C??c@_CoA?eA?O??@WCAX?S?AO?B?Cgm??C??_e__A?CgNOP??@?ICwcC?CgA_AI@EGHA??EC??J`[?CD_?i?GpAG??E?@GT?H__dOw??W_?E_{?@??QC??tTGcS?@?A?MJCGWB@@K?AF_?AQ@@???An_O?"


def decode(s):
    data = [ord(c) - 63 for c in s]
    if min(data) < 0 or max(data) > 63:
        raise ValueError("graph6 alphabet")
    if data[0] == 63:
        n = data[1] * 4096 + data[2] * 64 + data[3]
        data = data[4:]
    else:
        n = data.pop(0)
    digits = "".join(format(x, "06b") for x in data)
    edges = n * (n - 1) // 2
    if not edges <= len(digits) < edges + 6 or "1" in digits[edges:]:
        raise ValueError("graph6 length or padding")
    a = [0] * n
    pos = 0
    for v in range(n):
        for u in range(v):
            if digits[pos] == "1":
                a[u] |= 1 << v
                a[v] |= 1 << u
            pos += 1
    return a


def independent(a, k):
    # Return an independent k-set, or None after exhausting all possibilities.
    # Split at a vertex of largest remaining degree.
    def go(s, t):
        if t == 0:
            return []
        while s.bit_count() >= t:
            v = max((i for i in range(len(a)) if s >> i & 1), key=lambda i: (a[i] & s).bit_count())
            s ^= 1 << v
            rest = go(s & ~a[v], t - 1)
            if rest is not None:
                return [v] + rest
        return None

    return go((1 << len(a)) - 1, k)


def check(s, n, m, b):
    a = decode(s)
    if len(a) != n or sum(x.bit_count() for x in a) != 2 * m:
        raise ValueError("graph size")
    for v in range(n):
        for u in range(v):
            if (a[u] >> v & 1) and a[v] & a[u]:
                raise ValueError("triangle")
    if independent(a, b + 1) is not None:
        raise ValueError("independent set too large")
    witness = independent(a, b)
    if (
        witness is None
        or len(set(witness)) != b
        or any(a[x] >> y & 1 for x in witness for y in witness)
    ):
        raise ValueError("no lower witness")
    print(n, "vertices", m, "edges, triangle-free, independence number", b, sorted(witness))


if __name__ == "__main__":
    check(EXOO_39, 39, 167, 9)
    check(EXOO_46, 46, 222, 10)
    check(KOL_52, 52, 283, 11)
    check(NAGDA, 60, 349, 12)
    check(KOLODYAZHNY, 66, 420, 13)
