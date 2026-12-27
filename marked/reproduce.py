"""Reproduce the direct n >= 70 calculation. See GUIDE.md.

Default: all stages. With names: only the named stages, in the order below.
The paths stage needs a separately compiled marked/paths/close executable.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parent
STAGES = {
    "links": [
        ("../threshold/links13.py", [
            r"round 515 9042", r"round 92 3405", r"equality 0 0", r"Link test passed\.",
        ]),
        ("patterns70.py", [r"Four trace patterns\."]),
    ],
    "marks": [
        ("marks.py", [r"endpoints 8 10430 7541", r"Marked reduction verified\."]),
        ("supply.py --cycle-only", [r"spokes with three common neighbours 202"]),
    ],
    "paths": [
        ("paths/controls.py", [r"small instances passed [1-9][0-9]* rejected [1-9][0-9]* wrong totals rejected 3"]),
        ("paths/check.py", [
            r"done 13287 full 217186304 K5 7363307 .* fails 0 .*",
            r"done 19316 full 247020544 K5 8823784 .* fails 0 .*",
            r"done 439 full 16515072 K5 418338 .* fails 0 .*",
            r"All marked path checks passed\.",
        ]),
    ],
    "reserves": [
        ("paths/twosets.py", [r"two-set range 0 127 totals 143 [0-9]+ 6711858 30350 28720 95"]),
        ("paths/four.py", [r"triple exceptions 35 fourth placements 77651"]),
    ],
    "finish": [
        ("paths/dense70.py", [
            r"9 1 27 393 0 0 0 .*", r"9 0 25 12942 19 40 2 .*",
            r"10 1 33 307 0 0 0 .*", r"10 0 22 19802 4 2 2 .*",
            r"11 1 40 152 0 0 0 .*", r"11 0 18 11369 5 5 4 .*",
            r"12 1 48 92 0 0 0 .*", r"12 0 15 2500 3 3 2 .*",
            r"dense links 10 states 1330", r"transfer 525 10372 10", r"transfer 186 3796 0",
            r"transfer 95 3465 0", r"transfer 92 3405 0",
        ]),
    ],
    "example": [
        ("../level14/order73.py", [
            r"n=73, m=486, triangles=0, independent 14-sets: 246029 independent 15-sets: 0",
        ]),
    ],
}


def run(command, expected):
    script, *args = command.split()
    cmd = [sys.executable, "-I", "-B", "-u", str((ROOT / script).resolve()), *args]
    print("\nRunning", command, flush=True)
    t = perf_counter()
    pending = set(expected)
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True, encoding="utf-8") as child:
        for record in child.stdout:
            s = record.rstrip()
            print(s, flush=True)
            pending = {pat for pat in pending if re.fullmatch(pat, s) is None}
        if child.wait() != 0:
            raise RuntimeError(f"{command} failed with status {child.returncode}")
    if pending:
        raise ArithmeticError((command, "missing expected lines", sorted(pending)))
    print("Checked", command, "seconds", round(perf_counter() - t, 1), flush=True)


def stage_checks(stage):
    for name, patterns in STAGES[stage]:
        run(name, patterns)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stages", nargs="*", help="choose from " + ", ".join(STAGES))
    parser.add_argument("--jobs", type=int, default=1, choices=range(1, len(STAGES) + 1),
                        help="number of stages to run in parallel, default 1")
    args = parser.parse_args()
    chosen = set(args.stages or STAGES)
    if chosen - STAGES.keys():
        parser.error("unknown stages " + str(sorted(chosen - STAGES.keys())))
    if "paths" in chosen:
        exe = ROOT / "paths" / ("close.exe" if sys.platform == "win32" else "close")
        if not exe.is_file():
            parser.error(f"compile close.cpp first to {exe}")
    t = perf_counter()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(stage_checks, [k for k in STAGES if k in chosen]))
    print("\nCompleted", ", ".join(k for k in STAGES if k in chosen),
          "in", round(perf_counter() - t, 1), "seconds.")
    if chosen != set(STAGES):
        print("Partial run. Omitted", ", ".join(k for k in STAGES if k not in chosen))


if __name__ == "__main__":
    main()
