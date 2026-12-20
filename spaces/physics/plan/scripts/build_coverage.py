#!/usr/bin/env python3
"""Build the coverage map (data/coverage.yaml, data/map.csv) from the round-one audit files in
data/coverage_parts/, the overrides recorded after that audit, and each Ladder's 'Coverage owed'
section. Then write the generated tables into 02-map/README.md.
    python3 scripts/build_coverage.py"""
import re, csv, glob, pathlib, collections, yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
units = yaml.safe_load((ROOT / "data/units.yaml").read_text())["units"]
utitle = {u["id"]: u["title"] for u in units}
ov = yaml.safe_load((ROOT / "data/coverage_overrides.yaml").read_text())
bench = {}
for f in ("benchmark_core", "benchmark_beyond"):
    for it in yaml.safe_load((ROOT / f"data/{f}.yaml").read_text())["items"]: bench[it["id"]] = it
audit = []
for f in sorted(glob.glob(str(ROOT / "data/coverage_parts/*.yaml"))): audit += yaml.safe_load(open(f))["items"]
# what each Ladder says about the items it owes
owed = {}
for p in sorted((ROOT / "05-ladders").glob("L[0-9][0-9].md")):
    lid = p.stem
    m = re.search(r"^## Coverage owed\n(.*?)(?=^## |\Z)", p.read_text(), re.S | re.M)
    if not m: continue
    for seg in re.split(r"[;\n]", m.group(1)):
        ids = re.findall(r"B[BC]-\d{3}", seg)
        if not ids: continue
        ex = re.search(r"→\s*excluded[:\s]*(.*)$", seg.strip())
        rung = re.search(r"→\s*(R\d)", seg)
        owed[ids[0]] = (lid, ex.group(1).strip(" .`") if ex else None, rung.group(1) if rung else "")
items, unplaced = [], []
for a in audit:
    b = bench[a["id"]]
    it = {"id": a["id"], "area": b["area"], "name": b["name"], "type": b["type"],
          "level": b.get("level") or ("tier " + b.get("tier", "")), "round1": a["grade"]}
    where = list(a.get("where") or [])
    for rule in ov["moved"].values():
        if rule["from"] in where and any(k in b["name"] for k in rule["match"]):
            where = [rule["to"] if w == rule["from"] else w for w in where]
    if a["grade"] == "gap":
        if a["id"] in ov["added_after_audit"]:
            where = ov["added_after_audit"][a["id"]]; it["status"] = "added to trunk after audit"
        elif a["id"] in owed:
            lid, ex, rung = owed[a["id"]]
            if ex: it["excluded"] = ex; it["status"] = "excluded"
            else: where = [lid]; it["rung"] = f"{lid}-{rung}" if rung else lid; it["status"] = "taught in Ladder"
        else:
            unplaced.append(a["id"]); it["excluded"] = "UNPLACED"; it["status"] = "unplaced"
    else:
        it["status"] = "in trunk (named)" if a["grade"] == "explicit" else "in trunk (implied by a named item)"
    it["where"] = where
    items.append(it)
yaml.safe_dump({"built_from": "data/coverage_parts (round-one audit) + data/coverage_overrides.yaml + Ladder 'Coverage owed' sections",
                "items": items}, open(ROOT / "data/coverage.yaml", "w"), sort_keys=False, allow_unicode=True, width=1000)
with open(ROOT / "data/map.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "area", "item", "type", "level", "status", "where", "excluded_reason"])
    for it in items: w.writerow([it["id"], it["area"], it["name"], it["type"], it["level"], it["status"], " ".join(it["where"]), it.get("excluded", "")])
# tables for 02-map/README.md
AREAS = [("mechanics", "Classical mechanics"), ("em", "Electromagnetism and optics"), ("quantum", "Quantum mechanics"),
         ("thermal", "Thermodynamics and statistical mechanics"), ("relativity", "Special relativity"),
         ("math", "Mathematical methods"), ("general", "General and modern physics (exam level)"),
         ("qft", "Quantum field theory"), ("particle", "Particle physics"), ("nuclear", "Nuclear physics"),
         ("gr", "General relativity"), ("cosmology", "Cosmology"), ("astro", "Astrophysics"),
         ("condensed", "Condensed matter"), ("amo", "Atomic, molecular, optical"), ("qinfo", "Quantum information"),
         ("plasma", "Plasma physics"), ("fluids", "Fluids and continuum mechanics"), ("nonlinear", "Nonlinear dynamics"),
         ("soft_bio", "Soft matter and biological physics"), ("computational", "Computational physics"),
         ("experimental", "Experimental methods and statistics"), ("math_adv", "Advanced mathematics")]
ST = ["in trunk (named)", "in trunk (implied by a named item)", "added to trunk after audit", "taught in Ladder", "excluded", "unplaced"]
rows = ["| Area | Items | Named in trunk | Implied in trunk | Added after audit | Ladder only | Excluded | Main units |", "|---|---|---|---|---|---|---|---|"]
tot = collections.Counter()
for key, label in AREAS:
    sub = [it for it in items if it["area"] == key]
    c = collections.Counter(it["status"] for it in sub); tot.update(c)
    uc = collections.Counter(w for it in sub for w in it["where"][:1] if w.startswith("U"))
    rows.append(f"| {label} | {len(sub)} | {c[ST[0]]} | {c[ST[1]]} | {c[ST[2]]} | {c[ST[3]]} | {c[ST[4]] + c[ST[5]]} | {', '.join(u for u, _ in uc.most_common(5))} |")
rows.append(f"| **All** | **{len(items)}** | **{tot[ST[0]]}** | **{tot[ST[1]]}** | **{tot[ST[2]]}** | **{tot[ST[3]]}** | **{tot[ST[4]] + tot[ST[5]]}** | |")
t1 = "\n".join(rows)
ex = [it for it in items if it["status"] in ("excluded", "unplaced")]
t2 = "\n".join(["| Item | Area | Reason |", "|---|---|---|"] + [f"| {it['id']} {it['name']} | {it['area']} | {it['excluded']} |" for it in ex]) if ex else "No benchmark item is excluded."
lad = collections.defaultdict(list)
for it in items:
    if it["status"] == "taught in Ladder": lad[it["where"][0]].append(it["name"])
t3 = "\n".join(["| Ladder | Benchmark items it carries |", "|---|---|"] + [f"| {k} | {'; '.join(v)} |" for k, v in sorted(lad.items())])
tierA = [it for it in items if it["level"] == "tier A"]; cA = collections.Counter(it["status"] for it in tierA)
core = [it for it in items if it["id"].startswith("BC")]; cC = collections.Counter(it["status"] for it in core)
summ = (f"Of {len(core)} qualifying-exam items, {cC[ST[0]] + cC[ST[1]] + cC[ST[2]]} are taught in the trunk "
        f"({cC[ST[2]]} of them only after the audit), {cC[ST[3]]} in a Ladder, {cC[ST[4]]} excluded. "
        f"Of {len(tierA)} beyond-exam items rated 'any research physicist should know', "
        f"{cA[ST[0]] + cA[ST[1]] + cA[ST[2]]} are in the trunk ({cA[ST[2]]} only after the audit), {cA[ST[3]]} in a Ladder, {cA[ST[4]]} excluded.")
p = ROOT / "02-map/README.md"
if p.exists():
    t = p.read_text()
    for k, v in (("summary", summ), ("areas", t1), ("excluded", t2), ("ladders", t3)):
        t = re.sub(rf"<!-- generated:{k}:start -->.*?<!-- generated:{k}:end -->", lambda m: f"<!-- generated:{k}:start -->\n{v}\n<!-- generated:{k}:end -->", t, flags=re.S)
    p.write_text(t)
print(len(items), "items;", dict(tot)); print("unplaced:", unplaced); print(summ)
