#!/usr/bin/env python3
"""Parse 03-path/trunk-skeleton.md and check its internal consistency.
Usage: python3 tools/skeleton.py [--json]
Checks: unique ids, prerequisites exist and come earlier, move and cast names are valid."""
import re, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
MOVES = ["EXTEND","GLUE","COMPLETE","CHARACTERIZE","LINEARIZE","SPLIT","LOCALIZE","SYMMETRIZE",
         "TRANSLATE","DUALIZE","TRANSFER","ENCODE","APPROXIMATE","DENSIFY","COMPACTIFY","BOUND",
         "EXTREMIZE","FIX","INDUCT","DEFORM","DOUBLE-COUNT","RANDOMIZE","OBSTRUCT","COMPUTE"]
def cast_slugs():
    txt = (ROOT/"01-strategy/cast.md").read_text()
    return re.findall(r"^\| `([a-z0-9-]+)` \|", txt, flags=re.M)
def parse():
    txt = (ROOT/"03-path/trunk-skeleton.md").read_text()
    units, book, btitle = [], None, None
    for block in re.split(r"\n(?=### T\d\d\.\d\d |# Book \d+\. )", txt):
        m = re.match(r"# Book (\d+)\. (.+)", block)
        if m:
            book, btitle = int(m.group(1)), m.group(2).strip()
            dq = re.search(r"\*Driving question: (.+?)\*", block)
            units.append({"_book": book, "title": btitle, "question": dq.group(1) if dq else ""})
            # a book header block may be followed by unit blocks only after split
            continue
        m = re.match(r"### (T\d\d\.\d\d) (.+)", block)
        if not m: continue
        u = {"id": m.group(1), "title": m.group(2).strip(), "book": book}
        h = re.search(r"- hours: (\d+) \| requires: (.+)", block)
        u["hours"] = int(h.group(1))
        req = h.group(2).strip()
        u["requires"] = [] if req.startswith("none") else re.findall(r"T\d\d\.\d\d", req)
        mv = re.search(r"- moves\+: (.+?) \| moves: (.+)", block)
        u["moves_introduced"] = re.findall(r"[A-Z][A-Z-]+", mv.group(1)) if "none" not in mv.group(1) else []
        u["moves_used"] = re.findall(r"[A-Z][A-Z-]+", mv.group(2)) if "none" not in mv.group(2) and "all twenty" not in mv.group(2) else []
        c = re.search(r"- cast: (.+)", block).group(1)
        u["cast"] = [] if c.startswith(("none","all")) else [s.strip() for s in c.split(",")]
        u["content"] = re.search(r"- content: (.+)", block).group(1).strip()
        u["unlocks"] = re.search(r"- unlocks: (.+)", block).group(1).strip()
        units.append(u)
    return units
def main():
    items = parse()
    books = [x for x in items if "_book" in x]
    units = [x for x in items if "id" in x]
    errs, seen, slugs = [], [], set(cast_slugs())
    for u in units:
        if u["id"] in seen: errs.append(f"duplicate {u['id']}")
        for r in u["requires"]:
            if r not in seen: errs.append(f"{u['id']} requires {r} which is not earlier")
        for m in u["moves_introduced"]+u["moves_used"]:
            if m not in MOVES: errs.append(f"{u['id']} unknown move {m}")
        for c in u["cast"]:
            if c not in slugs: errs.append(f"{u['id']} unknown cast {c}")
        seen.append(u["id"])
    if "--json" in sys.argv:
        print(json.dumps({"books": books, "units": units}, indent=1)); return
    print(f"units: {len(units)}  books: {len(books)}  hours: {sum(u['hours'] for u in units)}")
    for b in books:
        us = [u for u in units if u["book"]==b["_book"]]
        print(f"  Book {b['_book']:>2} {b['title']:<38} units {len(us):>3}  hours {sum(u['hours'] for u in us):>4}")
    intro = {}
    for u in units:
        for m in u["moves_introduced"]: intro.setdefault(m, u["id"])
    use = {m: sum(1 for u in units if m in u["moves_used"]+u["moves_introduced"]) for m in MOVES}
    print("moves: first unit / number of units using")
    for m in MOVES: print(f"  {m:<13} {intro.get(m,'??????')}  {use[m]}")
    cu = {s: [u for u in units if s in u["cast"]] for s in slugs}
    print("cast: units / books")
    for s in sorted(slugs, key=lambda s: len(cu[s])):
        print(f"  {s:<18} {len(cu[s]):>3} / {len(set(u['book'] for u in cu[s]))}")
    print("ERRORS:" if errs else "no errors"); [print("  ", e) for e in errs]
if __name__ == "__main__": main()
