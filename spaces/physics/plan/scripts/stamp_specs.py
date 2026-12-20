#!/usr/bin/env python3
"""Write the generated registry block into every unit spec (between the registry:start/end markers),
so that Book, hours, prerequisites, Forms, Cast, Principles and the 'teaches' list in a spec can never
drift from data/units.yaml. Run from the plan root after any change to data/units.yaml:
    python3 scripts/stamp_specs.py"""
import re, pathlib, yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
fw = yaml.safe_load((ROOT / "data/framework.yaml").read_text())
units = yaml.safe_load((ROOT / "data/units.yaml").read_text())["units"]
title = {u["id"]: u["title"] for u in units}
fname = {f["id"]: f["name"] for f in fw["forms"]}
cname = {c["id"]: c["name"] for c in fw["cast"]}
pname = {p["id"]: p["name"] for p in fw["principles"]}
bname = {b["id"]: b["title"] for b in fw["books"]}
dependents = {u["id"]: [v["id"] for v in units if u["id"] in v["prereqs"]] for u in units}

def block(u):
    f = u.get("forms") or {}
    forms = []
    for role in ("forge", "use", "seed"):
        for x in f.get(role, []): forms.append(f"{x} {fname[x]} ({role})")
    rows = [
        ("Book", f"{u['book'][1:]} · {bname[u['book']]}"),
        ("Planned hours", str(u["hours"])),
        ("Prerequisites", ", ".join(f"{p} {title[p]}" for p in u["prereqs"]) or "none (school arithmetic)"),
        ("Needed by", ", ".join(dependents[u["id"]]) or "no later trunk unit (leaf)"),
        ("Entry point", u.get("entry", "–")),
        ("Forms", "; ".join(forms) or "–"),
        ("Cast", ", ".join(cname[c] for c in u.get("cast", [])) or "–"),
        ("Principles", ", ".join(pname[p] for p in u.get("principles", [])) or "–"),
        ("Sun question", u.get("sun", "–")),
        ("Volatility", u["volatility"]),
    ]
    s = "| | |\n|---|---|\n" + "\n".join(f"| **{k}** | {v} |" for k, v in rows)
    s += "\n\n**Teaches (the ledger entry for this unit):** " + "; ".join(u["teaches"]) + "."
    return s

n = 0
for u in units:
    p = ROOT / "04-units" / f"{u['id']}.md"
    if not p.exists(): continue
    t = p.read_text()
    new = f"<!-- registry:start -->\n{block(u)}\n<!-- registry:end -->"
    if "<!-- registry:start -->" in t:
        t = re.sub(r"<!-- registry:start -->.*?<!-- registry:end -->", lambda m: new, t, flags=re.S)
    else:
        head, _, rest = t.partition("\n")
        t = f"{head}\n\n{new}\n{rest}"
    t = re.sub(r"^# .*$", f"# {u['id']} — {u['title']}", t, count=1, flags=re.M)
    p.write_text(t); n += 1
print("stamped", n, "specs")
