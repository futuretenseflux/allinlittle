#!/usr/bin/env python3
"""Fill the generated blocks of 03-path.md from data/units.yaml and the Ladder files.
    python3 scripts/make_tables.py"""
import re, pathlib, yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
fw = yaml.safe_load((ROOT / "data/framework.yaml").read_text())
units = yaml.safe_load((ROOT / "data/units.yaml").read_text())["units"]
byid = {u["id"]: u for u in units}
order = [u["id"] for u in units]
fname = {f["id"]: f["name"] for f in fw["forms"]}

def anc(uid):
    seen, stack = set(), list(byid[uid]["prereqs"])
    while stack:
        x = stack.pop()
        if x not in seen: seen.add(x); stack += byid[x]["prereqs"]
    return seen
def hours(ids): return sum(byid[i]["hours"] for i in ids)

blocks = {}
# books
rows = ["| Book | Title | Units | Hours |", "|---|---|---|---|"]
for b in fw["books"]:
    us = [u for u in units if u["book"] == b["id"]]
    rows.append(f"| {b['id'][1:]} | {b['title']} | {us[0]['id']}–{us[-1]['id']} | {hours(u['id'] for u in us)} |")
rows.append(f"| | **Trunk** | **{len(units)} units** | **{hours(order)}** |")
blocks["books"] = "\n".join(rows)
# units
rows = ["| Unit | Title | Hours | Needs | Forms forged | Spec |", "|---|---|---|---|---|---|"]
for u in units:
    forged = ", ".join(fname[x] for x in (u.get("forms") or {}).get("forge", [])) or "–"
    rows.append(f"| {u['id']} | {u['title']} | {u['hours']} | {', '.join(u['prereqs']) or '–'} | {forged} | [spec](04-units/{u['id']}.md) |")
blocks["units"] = "\n".join(rows)
# graph
g = ["```mermaid", "graph LR"]
for u in units:
    g.append(f'  {u["id"]}["{u["id"]} {u["title"]}"]')
for u in units:
    for p in u["prereqs"]: g.append(f"  {p} --> {u['id']}")
g.append("```")
blocks["graph"] = "\n".join(g)
# ladders
lad = []
for p in sorted((ROOT / "05-ladders").glob("L[0-9][0-9].md")):
    t = p.read_text()
    title = re.search(r"^# (L\d\d) — (.*)$", t, re.M)
    if not title or title.group(1) == "L00": continue
    starts = re.search(r"\*\*Starts from\*\*\s*\|\s*(.*?)\s*\|\s*$", t, re.M)
    hrs = re.search(r"\*\*Hours\*\*\s*\|\s*(.*?)\s*\|\s*$", t, re.M)
    rungs = re.findall(r"^### (L\d\d-R\d+) — (.*)$", t, re.M)
    su = sorted(set(re.findall(r"U\d\d", starts.group(1) if starts else "")), key=order.index)
    lad.append((title.group(1), title.group(2), su, hrs.group(1) if hrs else "", rungs, p.name))
rows = ["| Ladder | Field | Starts from | Trunk hours needed first | Rungs |", "|---|---|---|---|---|"]
for lid, name, su, hrs, rungs, fn in lad:
    need = set(su)
    for s in su: need |= anc(s)
    rows.append(f"| [{lid}](05-ladders/{fn}) | {name} | {', '.join(su)} | {hours(need)} | " +
                "; ".join(re.sub(r"\s*\(.*?\)\s*$", "", r[1]) for r in rungs) + " |")
blocks["ladders"] = "\n".join(rows) if lad else "(Ladders not yet written.)"
# routes
targets = [("Lagrangian and Hamiltonian mechanics", ["U12"]), ("Electrodynamics complete", ["U22"]),
           ("Statistical mechanics (classical)", ["U27"]), ("Quantum mechanics to qualifying-exam level", ["U37", "U38"]),
           ("The four qualifying-exam subjects", ["U14", "U22", "U27", "U37", "U38", "U39", "U40"]),
           ("General relativity and black holes", ["U55"]), ("Condensed matter to topology", ["U44"]),
           ("Quantum field theory to renormalisation", ["U49"]), ("The Standard Model", ["U51"]),
           ("Cosmology", ["U60"]), ("Whole trunk", order)]
rows = ["| Destination | Last unit(s) | Units on the route | Hours |", "|---|---|---|---|"]
for name, ts in targets:
    need = set(ts)
    for t in ts: need |= anc(t)
    rows.append(f"| {name} | {', '.join(ts) if len(ts) < 8 else 'U62'} | {len(need)} | {hours(need)} |")
blocks["routes"] = "\n".join(rows)

p = ROOT / "03-path.md"; t = p.read_text()
for k, v in blocks.items():
    t = re.sub(rf"<!-- generated:{k}:start -->.*?<!-- generated:{k}:end -->",
               lambda m: f"<!-- generated:{k}:start -->\n{v}\n<!-- generated:{k}:end -->", t, flags=re.S)
p.write_text(t)
print("03-path.md tables written;", len(lad), "ladders found")
