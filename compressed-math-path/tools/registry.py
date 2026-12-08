#!/usr/bin/env python3
"""Build the machine-readable registry of the whole plan from the spec files.

Usage: python3 tools/registry.py            # writes 03-path/registry.json and prints a summary
Import: from registry import load_registry  # returns the same structure as a dict

The registry is derived data. The spec files and the two skeletons are the sources of truth.
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import skeleton as sk
import validate as v
import validate_canopy as vc


def load_registry():
    sk_items = sk.parse()
    books = {b["_book"]: {"n": b["_book"], "title": b["title"], "question": b["question"]}
             for b in sk_items if "_book" in b}
    skel = [u for u in sk_items if "id" in u]
    order = [u["id"] for u in skel]
    items = v.load_items()
    units = {}
    # trunk
    files = {f.name[:6]: f for f in sorted((ROOT / "04-units/trunk").glob("T*.md"))}
    for u in skel:
        uid = u["id"]
        rec = {"id": uid, "kind": "trunk", "title": u["title"], "book": u["book"], "hours": u["hours"],
               "requires": u["requires"], "moves_introduced": u["moves_introduced"],
               "moves_used": u["moves_used"], "cast": u["cast"], "instruments": [], "keystones": [],
               "rosetta": [], "covers": [], "beats": [], "problems": [], "has_spec": False,
               "skeleton_content": u["content"], "file": None, "leaves": "", "removal": ""}
        f = files.get(uid)
        if f:
            fm, sec, beats, probs, errs, _ = v.parse_spec(f)
            if fm and "_yaml_error" not in fm:
                rec.update({"has_spec": True, "file": str(f.relative_to(ROOT)),
                            "requires": [str(x) for x in (fm.get("requires") or [])],
                            "moves_introduced": fm.get("moves_introduced") or [],
                            "moves_used": fm.get("moves_used") or [],
                            "cast": fm.get("cast") or [], "instruments": fm.get("instruments") or [],
                            "keystones": fm.get("keystones") or [], "rosetta": fm.get("rosetta") or [],
                            "covers": [c for c in (fm.get("covers") or []) if c in items],
                            "spec_hours": fm.get("hours"),
                            "beats": beats,
                            "problems": [dict(p, id=f"{uid}-P{p['n']}") for p in probs],
                            "leaves": "\n".join(sec.get("Leaves the reader with", [])).strip(),
                            "removal": " ".join(sec.get("Removal test", [])).strip(),
                            "words": len(re.findall(r"\S+", f.read_text(encoding="utf-8")))})
        units[uid] = rec
    # canopy
    shared, dests = vc.canopy_skeleton()
    for rid, (f, fm, sec, text) in vc.all_rungs().items():
        if not fm or "_yaml_error" in fm:
            continue
        beats, probs = [], []
        for line in sec.get("Beats", []):
            m = v.BEAT_RE.match(line.strip())
            if m: beats.append({"n": int(m.group(1)), "tag": m.group(2), "text": m.group(3)})
        for line in sec.get("Problems", []):
            m = v.PROB_RE.match(line.strip())
            if m: probs.append({"n": int(m.group(1)), "id": f"{rid}-P{m.group(1)}", "role": m.group(2),
                                "kind": m.group(3), "tags": [t.strip() for t in m.group(4).split(",")],
                                "beat": int(m.group(5)), "text": m.group(6)})
        units[rid] = {"id": rid, "kind": fm.get("kind"), "title": fm.get("title"), "hours": fm.get("hours"),
                      "requires": [str(x) for x in (fm.get("requires") or [])],
                      "destinations": fm.get("destinations") or [], "moves_used": fm.get("moves_used") or [],
                      "moves_introduced": [], "cast": fm.get("cast") or [], "sources": fm.get("sources") or [],
                      "beats": beats, "problems": probs, "has_spec": True, "file": str(f.relative_to(ROOT)),
                      "leaves": "\n".join(sec.get("Leaves the reader with", [])).strip(),
                      "removal": " ".join(sec.get("Removal test", [])).strip(),
                      "words": len(re.findall(r"\S+", text))}
    for sid, s in shared.items():
        if sid not in units:
            units[sid] = {"id": sid, "kind": "shared", "title": s["title"], "hours": s["hours"],
                          "requires": s["requires"], "destinations": s["used_by"], "moves_used": [],
                          "moves_introduced": [], "cast": [], "beats": [], "problems": [], "has_spec": False,
                          "file": None, "leaves": "", "removal": ""}
    destinations = {}
    for f in sorted((ROOT / "04-units/destinations").glob("*.md")):
        fm, sec, text = vc.load(f)
        if not fm or "_yaml_error" in fm or "id" not in fm:
            continue
        destinations[fm["id"]] = {"id": fm["id"], "title": fm.get("title"), "arxiv": fm.get("arxiv"),
                                  "msc": fm.get("msc"), "ladder": [str(x) for x in (fm.get("ladder") or [])],
                                  "optional": [str(x) for x in (fm.get("optional") or [])],
                                  "hours": fm.get("hours"), "as_of": fm.get("as_of"),
                                  "file": str(f.relative_to(ROOT)), "words": len(re.findall(r"\S+", text))}
    for did, d in dests.items():
        destinations.setdefault(did, {"id": did, "title": d["field"], "ladder": [], "optional": [],
                                      "file": None})
    reg = {"books": books, "order": order, "units": units, "destinations": destinations,
           "n_items": len(items)}
    _imply_move_debuts(reg)
    return reg


def _imply_move_debuts(reg):
    """A move must be met before it is used. If a unit uses a move whose debut unit is not
    among its prerequisites, the debut unit becomes an implied prerequisite ("implied")."""
    U, order = reg["units"], reg["order"]
    debut = {}
    for x in order:
        for m in U[x].get("moves_introduced", []):
            debut.setdefault(m, x)
    pos = {x: i for i, x in enumerate(order)}
    rest = [x for x in U if x not in pos]
    for x in list(order) + rest:
        U[x]["implied"] = []
        mine = set(U[x].get("moves_introduced", []))
        for m in U[x].get("moves_used", []):
            d = debut.get(m)
            if not d or m in mine or d == x:
                continue
            if x in pos and pos[d] > pos[x]:
                continue  # reported by the order check instead
            if d not in closure(reg, [x]):
                U[x]["implied"].append(d)


def closure(reg, targets):
    """All units needed for the targets (transitive prerequisites), targets included."""
    need, stack = set(), list(targets)
    while stack:
        x = stack.pop()
        if x in need or x not in reg["units"]:
            continue
        need.add(x)
        stack.extend(reg["units"][x]["requires"])
        stack.extend(reg["units"][x].get("implied", []))
    return need


def main():
    reg = load_registry()
    out = ROOT / "03-path/registry.json"
    out.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")
    U = reg["units"]
    trunk = [u for u in U.values() if u["kind"] == "trunk"]
    print(f"trunk units: {len(trunk)} (with spec: {sum(u['has_spec'] for u in trunk)}), "
          f"hours {sum(u['hours'] for u in trunk)}")
    for k in ("shared", "field"):
        us = [u for u in U.values() if u["kind"] == k]
        print(f"{k} rungs: {len(us)} (with spec: {sum(u['has_spec'] for u in us)}), "
              f"hours {sum((u['hours'] or 0) for u in us)}")
    d = reg["destinations"]
    print(f"destinations: {len(d)} (with file: {sum(1 for x in d.values() if x.get('file'))})")
    print(f"problems: trunk {sum(len(u['problems']) for u in trunk)}, "
          f"rungs {sum(len(u['problems']) for u in U.values() if u['kind'] != 'trunk')}")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
