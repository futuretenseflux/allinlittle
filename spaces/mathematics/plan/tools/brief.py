#!/usr/bin/env python3
"""Expand a unit spec into a full build brief.

Usage:
  python3 tools/brief.py T05.08            # brief to stdout
  python3 tools/brief.py T05.08 --compact  # indirect prerequisites reduced to their terms
  python3 tools/brief.py S05               # works for rungs too

The brief contains everything a builder may assume and must follow:
  1. the spec;  2. the reader's state on arrival (ledgers of all prerequisite units, nearest first);
  3. where the unit sits (previous, next, dependants);
  4. move cards for every move the spec mentions, cast/Rosetta/keystone rows, instruments with this unit's presets;
  5. the acceptance checklist.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import registry as R


def move_card(name):
    t = (ROOT / "01-strategy/moves.md").read_text(encoding="utf-8")
    m = re.search(rf"### \d+\. {re.escape(name)}\n(.+?)(?=\n### |\n---|\n## )", t, flags=re.S)
    return f"### {name}\n{m.group(1).strip()}" if m else f"### {name}\n(card not found)"


def table_rows(path, keys, col=0):
    out = []
    for line in (ROOT / path).read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            cell = line.split("|")[col + 1].strip().strip("`")
            if cell in keys:
                out.append(line)
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); return
    uid = args[0]; compact = "--compact" in sys.argv
    reg = R.load_registry(); U = reg["units"]
    if uid not in U or not U[uid].get("file"):
        print(f"No spec file for {uid}."); return
    u = U[uid]
    need = R.closure(reg, [uid]) - {uid}
    pos = {x: i for i, x in enumerate(reg["order"])}
    ordered = sorted(need, key=lambda x: (0, -pos[x]) if x in pos else (-1, 0))
    direct = set(u["requires"])
    P = print
    P(f"# Build brief for {uid} {u['title']}\n")
    P("Read `05-builders-guide/conventions.md` and `05-builders-guide/style-guide.md` first. "
      "Follow `05-builders-guide/build-procedure.md`. You may assume exactly what Part 2 lists.\n")
    P("## Part 1. The spec\n")
    P((ROOT / u["file"]).read_text(encoding="utf-8"))
    P("\n## Part 2. The reader's state on arrival\n")
    P(f"The reader has completed {len(need)} earlier units "
      f"({sum((U[x]['hours'] or 0) for x in need)} planned hours). "
      "Direct prerequisites are given in full; nearest first.\n")
    for x in ordered:
        ux = U[x]
        if not ux.get("leaves"):
            P(f"### {x} {ux['title']}\n(no spec yet; skeleton: {ux.get('skeleton_content', '')[:300]})\n"); continue
        if x in direct or not compact:
            P(f"### {x} {ux['title']}" + (" (direct prerequisite)" if x in direct else "") + f"\n{ux['leaves']}\n")
        else:
            terms = next((l for l in ux["leaves"].splitlines() if l.strip().startswith("- Terms")), "")
            P(f"### {x} {ux['title']}\n{terms}\n")
    P("## Part 3. Where this unit sits\n")
    order = reg["order"]
    if uid in pos:
        i = pos[uid]
        prev = order[i - 1] if i > 0 else None
        nxt = order[i + 1] if i + 1 < len(order) else None
        if prev: P(f"- Read just before it: {prev} {U[prev]['title']}")
        if nxt: P(f"- Next unit in reading order (the ledger's last sentence points here): {nxt} {U[nxt]['title']}")
    users = [x for x in U if uid in U[x].get("requires", [])]
    if users: P("- Units that build directly on this one: " + "; ".join(f"{x} {U[x]['title']}" for x in users[:12]))
    P("\n## Part 4. Strategy cards and instruments\n")
    spec_text = (ROOT / u["file"]).read_text(encoding="utf-8")
    import validate as V
    named = list(u.get("moves_introduced", [])) + [x for x in u.get("moves_used", []) if x not in u.get("moves_introduced", [])]
    mentioned = [m for m in V.MOVES if m not in named and re.search(rf"(?<![A-Za-z-]){re.escape(m)}(?![A-Za-z-])", spec_text)]
    for m in named + mentioned:
        P(move_card(m) + "\n")
    held = []
    for x in sorted(need, key=lambda x: pos.get(x, -1)):
        for m in U[x].get("moves_introduced", []):
            if m not in held and m not in named + mentioned: held.append(m)
    if held:
        P("### Moves the reader already holds (one line each; recall the recipe in a sentence when you use one)\n")
        mt = (ROOT / "01-strategy/moves.md").read_text(encoding="utf-8")
        for m in held:
            c = re.search(rf"### \d+\. {re.escape(m)}\n(.+?)(?=\n### |\n---|\n## )", mt, flags=re.S)
            rec = re.search(r"\*\*Recipe:\*\* (.+)", c.group(1)) if c else None
            P(f"- **{m}**: {rec.group(1).strip() if rec else ''}")
        P("")
    for ins in u.get("instruments", []):
        f = ROOT / "04-units/instruments" / f"{ins}.md"
        if not f.exists(): continue
        t = f.read_text(encoding="utf-8")
        head = t.split("## Presets")[0].strip()
        rows = [l for l in t.splitlines() if l.startswith(f"| {uid} ")]
        P(head.replace("# Instrument:", "### Instrument:").replace("\n## ", "\n#### ") + "\n")
        if rows: P("#### Presets this unit asks for\n| Unit | Preset | What the reader does with it |\n|---|---|---|\n" + "\n".join(rows) + "\n")
    rows = table_rows("01-strategy/cast.md", set(u.get("cast", [])))
    if rows: P("### Cast\n| Slug | Character | Debut | Arc |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
    rows = table_rows("01-strategy/rosetta.md", set(u.get("rosetta", [])))
    if rows: P("### Rosetta stones\n| ID | Left | Right | Sample entries | Where it breaks | Units |\n|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
    rows = table_rows("01-strategy/keystones.md", set(u.get("keystones", [])))
    if rows: P("### Keystones\n| Slug | Keystone | Returns |\n|---|---|---|\n" + "\n".join(rows) + "\n")
    P("## Part 5. Acceptance checklist\n")
    t = (ROOT / "05-builders-guide/build-procedure.md").read_text(encoding="utf-8")
    m = re.search(r"## Step 4\..+?\n\n(.+?)\n\n## Step 5", t, flags=re.S)
    P(m.group(1) if m else "(see build-procedure.md, Step 4)")


if __name__ == "__main__":
    main()
