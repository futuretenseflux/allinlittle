#!/usr/bin/env python3
"""Removal test on problems, applied.

A problem is cut when ALL of these hold:
  1. its role is `wield` (it applies; it carries no story role);
  2. every technique or problem-type item it is tagged with is exercised by at least three
     other problems that stay;
  3. its beat keeps at least one other problem;
  4. no other line of the spec refers to it by number;
  5. its unit keeps at least 9 problems.
Cut problems are not thrown away: they are moved to `04-units/reserve-problems.md`, the
stock from which the optional gauntlets are built. Problem numbers of the remaining problems
do not change (identifiers are stable), so a unit's numbering may show gaps.

Usage: python3 tools/prune_problems.py            # dry run: report only
       python3 tools/prune_problems.py --apply    # edit specs, append to the reserve file
"""
import re, sys, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import validate as V

ITEM = re.compile(r"^[A-Z]{3}-[TP]-\d+$")


def load():
    units = []
    for f in sorted((ROOT / "04-units/trunk").glob("T*.md")):
        text = f.read_text(encoding="utf-8")
        probs = []
        for line in text.splitlines():
            m = V.PROB_RE.match(line)
            if m:
                tags = [t.strip() for t in m.group(4).split(",")]
                probs.append({"n": int(m.group(1)), "role": m.group(2), "tags": tags,
                              "beat": int(m.group(5)), "line": line})
        units.append({"id": f.name[:6], "file": f, "text": text, "probs": probs})
    return units


def main():
    apply = "--apply" in sys.argv
    units = load()
    uses = collections.Counter()
    for u in units:
        for p in u["probs"]:
            for t in set(p["tags"]):
                if ITEM.match(t): uses[t] += 1
    cut = []
    for u in units:
        keep_n = len(u["probs"])
        beat_n = collections.Counter(p["beat"] for p in u["probs"])
        for p in sorted(u["probs"], key=lambda p: -p["n"]):
            items = [t for t in set(p["tags"]) if ITEM.match(t)]
            if p["role"] != "wield" or not items: continue
            if any(uses[t] - 1 < 3 for t in items): continue
            if beat_n[p["beat"]] < 2 or keep_n <= 9: continue
            others = u["text"].replace(p["line"], "")
            if re.search(rf"\bP{p['n']}\b", others): continue
            cut.append((u, p)); keep_n -= 1; beat_n[p["beat"]] -= 1
            for t in items: uses[t] -= 1
    print(f"problems: {sum(len(u['probs']) for u in units)}; cut by the removal test: {len(cut)}; "
          f"units touched: {len({u['id'] for u, _ in cut})}")
    if not apply:
        return
    res = ROOT / "04-units/reserve-problems.md"
    head = ("# Reserve problems\n\nProblems removed from the path by the removal test "
            "(`tools/prune_problems.py`): each applied techniques that at least three other "
            "problems already exercise, and nothing in its unit depended on it. They are the "
            "stock for the optional gauntlets (`gauntlets.md`). Numbers are the original ones.\n")
    body = res.read_text(encoding="utf-8") if res.exists() else head
    by = collections.defaultdict(list)
    for u, p in cut: by[u["id"]].append(p)
    for u in units:
        if u["id"] not in by: continue
        text = u["text"]
        body += f"\n## {u['id']}\n\n"
        for p in sorted(by[u["id"]], key=lambda p: p["n"]):
            text = text.replace(p["line"] + "\n", "")
            body += p["line"] + "\n"
        u["file"].write_text(text, encoding="utf-8")
    res.write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
