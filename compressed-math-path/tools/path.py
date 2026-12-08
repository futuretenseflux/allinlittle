#!/usr/bin/env python3
"""Print the shortest route to a unit or a destination.

Usage:
  python3 tools/path.py D-AG              # everything needed to reach algebraic geometry's frontier units
  python3 tools/path.py T07.03            # everything needed before (and including) one unit
  python3 tools/path.py D-PR --known 1,2  # assume Books 1 and 2 are already known (entry E1)
  python3 tools/path.py --table           # the whole trunk in path order (used for 03-path/path.md)

The route is the transitive closure of prerequisites, listed in path order. Units of Books
given with --known are dropped: the reader passes their gates or reads the matching bridge.
"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import registry as R


def route(reg, target, known=()):
    U, order, D = reg["units"], reg["order"], reg["destinations"]
    if target in D:
        lad = [x for x in D[target]["ladder"] if x not in ("F1", "F2")]
        need = R.closure(reg, lad)
        ladder = D[target]["ladder"]
    else:
        need = R.closure(reg, [target]); ladder = []
    trunk = [u for u in order if u in need and U[u]["book"] not in known]
    rungs = [x for x in ladder if x in U]
    extra = sorted(x for x in need if not x.startswith("T") and x not in rungs)
    return trunk, extra + rungs, ladder


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    reg = R.load_registry()
    U = reg["units"]
    known = ()
    if "--known" in sys.argv:
        known = tuple(int(x) for x in sys.argv[sys.argv.index("--known") + 1].split(","))
        args = [a for a in args if a != sys.argv[sys.argv.index("--known") + 1]]
    if "--table" in sys.argv:
        print("| # | Unit | Title | Hours | Requires |"); print("|---|---|---|---|---|")
        for i, uid in enumerate(reg["order"], 1):
            u = U[uid]
            print(f"| {i} | {uid} | {u['title']} | {u['hours']} | {', '.join(u['requires']) or 'none'} |")
        return
    if not args:
        print(__doc__); return
    target = args[0]
    trunk, rungs, ladder = route(reg, target, known)
    th = sum(U[x]["hours"] for x in trunk)
    rh = sum((U[x]["hours"] or 0) for x in rungs)
    all_h = sum(U[x]["hours"] for x in reg["order"])
    print(f"Route to {target}" + (f" (Books {known} assumed known)" if known else ""))
    print(f"Trunk units needed: {len(trunk)} of {len(reg['order'])}, {th} of {all_h} planned hours")
    book = None
    for x in trunk:
        if U[x]["book"] != book:
            book = U[x]["book"]; print(f"  Book {book}. {reg['books'][book]['title']}")
        print(f"    {x}  {U[x]['title']}  ({U[x]['hours']} h)")
    if rungs:
        print(f"Ladder rungs: {len(rungs)}, {rh} planned hours")
        for x in rungs:
            print(f"    {x}  {U[x]['title']}  ({U[x]['hours']} h)")
    if ladder:
        print("Then: F1 Frontier map (about 20 h), F2 Apprenticeship (40 h or more); see frontier-protocol.md")
    print(f"Total planned hours before the frontier units: {th + rh}")


if __name__ == "__main__":
    main()
