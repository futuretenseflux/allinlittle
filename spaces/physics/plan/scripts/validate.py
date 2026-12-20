#!/usr/bin/env python3
"""Mechanical checks on the plan. Run from the plan root:  python3 scripts/validate.py
Writes 08-quality/results/validation_report.md and exits non-zero if any hard check fails.
Hard checks are things that must be true; soft checks are reported as warnings."""
import re, sys, pathlib, collections, yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
fw = yaml.safe_load((ROOT / "data/framework.yaml").read_text())
units = yaml.safe_load((ROOT / "data/units.yaml").read_text())["units"]
errors, warns, lines = [], [], []
def err(m): errors.append(m)
def warn(m): warns.append(m)
def out(m=""): lines.append(m)

ids = [u["id"] for u in units]
pos = {u: i for i, u in enumerate(ids)}
byid = {u["id"]: u for u in units}
form_ids = [f["id"] for f in fw["forms"]]
tech_ids = [t["id"] for t in fw["techniques"]]
kind_ids = [k["id"] for k in fw["problem_kinds"]]
book_of = {u["id"]: u["book"] for u in units}

# 1 ── order and prerequisites
for u in units:
    for x in u["teaches"]:
        if not isinstance(x, str): err(f"{u['id']}: a 'teaches' line is not plain text (quote lines containing a colon): {x}")
if len(set(ids)) != len(ids): err("duplicate unit ids")
for u in units:
    for p in u["prereqs"]:
        if p not in pos: err(f"{u['id']}: unknown prerequisite {p}")
        elif pos[p] >= pos[u["id"]]: err(f"{u['id']}: prerequisite {p} does not precede it")
def ancestors(uid, memo={}):
    if uid in memo: return memo[uid]
    s = set()
    for p in byid[uid]["prereqs"]:
        s.add(p); s |= ancestors(p)
    memo[uid] = s
    return s
# 2 ── Forms: forged once, seeds before, uses after, recurrence
forge, uses, seeds = {}, collections.defaultdict(list), collections.defaultdict(list)
for u in units:
    f = u.get("forms") or {}
    for x in f.get("forge", []):
        if x in forge: err(f"{x} forged twice ({forge[x]}, {u['id']})")
        forge[x] = u["id"]
    for x in f.get("use", []): uses[x].append(u["id"])
    for x in f.get("seed", []): seeds[x].append(u["id"])
    for x in f.get("forge", []) + f.get("use", []) + f.get("seed", []):
        if x not in form_ids: err(f"{u['id']}: unknown form {x}")
out("## Forms: where each is forged and recognised\n")
out("| Form | Name | Seeds | Forged | Recognised in | Books reached |")
out("|---|---|---|---|---|---|")
for f in fw["forms"]:
    x = f["id"]
    if x not in forge: err(f"{x} is never forged"); continue
    for s in seeds[x]:
        if pos[s] >= pos[forge[x]]: err(f"{x}: seed in {s} is not before its forge {forge[x]}")
    for s in uses[x]:
        if pos[s] <= pos[forge[x]]: err(f"{x}: use in {s} is not after its forge {forge[x]}")
        elif forge[x] not in ancestors(s): err(f"{x}: used in {s}, which does not descend from its forge {forge[x]} (a reader on the shortest route would not have met it)")
    books = sorted({book_of[s] for s in uses[x]} - {book_of[forge[x]]})
    if len(uses[x]) < 3: err(f"{x} {f['name']}: recognised in only {len(uses[x])} later units (rule: at least 3)")
    if len(books) < 2: err(f"{x} {f['name']}: recognised in only {len(books)} other Books (rule: at least 2)")
    out(f"| {x} | {f['name']} | {', '.join(seeds[x]) or '–'} | {forge[x]} | {', '.join(uses[x])} | {len(books)} |")
tot_uses = sum(len(v) for v in uses.values())
out(f"\n25 Forms are forged once each and recognised {tot_uses} times in later units "
    f"(mean {tot_uses/len(form_ids):.1f} recognitions per Form).\n")

# 3 ── the Sun question appears in Books 0–VIII
sun_books = {u["book"] for u in units if u.get("sun")}
for b in fw["books"][:-1]:
    if b["id"] not in sun_books: err(f"Sun question missing from {b['id']}")

# 4 ── structural removal test
dependents = collections.defaultdict(list)
for u in units:
    for p in u["prereqs"]: dependents[p].append(u["id"])
out("## Structural removal test\n")
out("A unit with no dependents is a leaf: nothing later in the trunk needs it, so it must justify itself by coverage alone "
    "(see `02-map/README.md`) or by the Ladders that start from it.\n")
leaves = [u for u in ids if not dependents[u]]
out("Leaves: " + ", ".join(leaves) + "\n")

# 5 ── hours
out("## Hours\n")
out("| Book | Title | Units | Hours |")
out("|---|---|---|---|")
tot = 0
for b in fw["books"]:
    us = [u for u in units if u["book"] == b["id"]]
    h = sum(u["hours"] for u in us); tot += h
    out(f"| {b['id'][1:]} | {b['title']} | {us[0]['id']}–{us[-1]['id']} | {h} |")
out(f"| | **Trunk** | **{len(units)}** | **{tot}** |\n")
n_teach = sum(len(u["teaches"]) for u in units)
out(f"Ledger: {n_teach} taught items across {len(units)} units.\n")

# 6 ── unit specs
SECTIONS = ["Purpose", "Removal test", "Reader can afterwards", "Arc", "Must contain", "Problems",
            "Artifacts", "Seed card", "Rosetta lines", "Traps", "Hand-offs", "Volatile references"]
spec_dir = ROOT / "04-units"
problems, seeds_total, spec_count = [], 0, 0
reg_keys = set()
regfile = ROOT / "07-frontier/register.yaml"
if regfile.exists():
    reg_keys = {e["key"] for e in yaml.safe_load(regfile.read_text())["entries"]}
used_keys = collections.defaultdict(list)
for u in units:
    p = spec_dir / f"{u['id']}.md"
    if not p.exists():
        warn(f"{u['id']}: spec missing"); continue
    spec_count += 1
    text = p.read_text()
    for s in SECTIONS:
        if not re.search(rf"^## {re.escape(s)}", text, re.M): err(f"{u['id']}: section '{s}' missing")
    body = re.sub(r"<!-- registry:start -->.*?<!-- registry:end -->", "", text, flags=re.S)
    words = len(re.sub(r"```.*?```", "", body, flags=re.S).split())
    if words > 1150: warn(f"{u['id']}: spec prose is {words} words (target under 1,000)")
    m = re.search(r"^## Problems.*?```yaml\n(.*?)```", text, re.S | re.M)
    if not m: err(f"{u['id']}: no YAML problems block"); continue
    try: plist = yaml.safe_load(m.group(1))
    except Exception as e: err(f"{u['id']}: problems YAML does not parse: {e}"); continue
    if not (5 <= len(plist) <= 9): warn(f"{u['id']}: {len(plist)} problems (expected 5–9)")
    kinds = set()
    for q in plist:
        q["unit"] = u["id"]; problems.append(q); kinds.add(q.get("kind"))
        if q.get("kind") not in kind_ids: err(f"{q.get('id')}: unknown kind {q.get('kind')}")
        for t in q.get("techniques", []):
            if t not in tech_ids: err(f"{q.get('id')}: unknown technique {t}")
        if not q.get("techniques"): err(f"{q.get('id')}: no techniques")
        if not q.get("why"): err(f"{q.get('id')}: no removal-test line ('why')")
        if not str(q.get("id", "")).startswith(u["id"] + "-P"): err(f"{u['id']}: bad problem id {q.get('id')}")
    if u["id"] != "U62":
        if "estimate" not in kinds: warn(f"{u['id']}: no estimate problem")
        if "regenerate" not in kinds: warn(f"{u['id']}: no regenerate problem")
    if sum(1 for q in plist if q.get("gate")) != 3: warn(f"{u['id']}: gate problems != 3")
    sc = re.search(r"^## Seed card\n(.*?)(?=^## )", text, re.S | re.M)
    if sc:
        n = len(re.findall(r"^\s*(?:[-*]|\d+\.)\s", sc.group(1), re.M))
        seeds_total += n
        if n > 8: warn(f"{u['id']}: {n} seed-card lines (limit 8, the last being the drill)")
    f = u.get("forms") or {}
    ros = re.search(r"^## Rosetta lines\n(.*?)(?=^## )", text, re.S | re.M)
    for x in f.get("forge", []) + f.get("use", []) + f.get("seed", []):
        if not ros or x not in ros.group(1): err(f"{u['id']}: Rosetta lines do not mention {x}")
    for k in re.findall(r"\{\{R:([a-z0-9_]+)\}\}", text):
        used_keys[k].append(u["id"])
        if reg_keys and k not in reg_keys: err(f"{u['id']}: register key {k} not in register")
    if u.get("sun") and "Sun" not in text: err(f"{u['id']}: Sun beat missing from spec")

if problems:
    out("## Problems\n")
    out(f"{len(problems)} problems in {spec_count} unit specs "
        f"(mean {len(problems)/max(spec_count,1):.1f} per unit).\n")
    kc = collections.Counter(q["kind"] for q in problems)
    out("By kind: " + ", ".join(f"{k} {kc[k]}" for k in kind_ids) + ".\n")
    tcount = collections.defaultdict(set)
    for q in problems:
        for t in q.get("techniques", []): tcount[t].add(q["unit"])
    out("### Technique coverage (rule: every technique practised in at least two different units)\n")
    out("| Technique | Name | Problems | Units |")
    out("|---|---|---|---|")
    for t in fw["techniques"]:
        n = sum(1 for q in problems if t["id"] in q.get("techniques", []))
        us = sorted(tcount[t["id"]])
        out(f"| {t['id']} | {t['name']} | {n} | {', '.join(us)} |")
        if spec_count == len(units) and len(us) < 2:
            err(f"{t['id']} {t['name']}: practised in {len(us)} unit(s) (rule: at least 2)")
    # problem removal test: a problem is flagged if every one of its techniques is practised in 4+ other units
    # and it is not a gate, estimate, regenerate, experiment or data problem
    flagged = []
    for q in problems:
        if q.get("gate") or q["kind"] in ("estimate", "regenerate", "experiment", "data", "open"): continue
        if all(len(tcount[t] - {q["unit"]}) >= 4 for t in q["techniques"]): flagged.append(q["id"])
    out(f"\n### Problem removal test\n\n{len(flagged)} problems carry no technique that is scarce elsewhere "
        f"(each of their techniques is practised in four or more other units). They stay only if their `why` line "
        f"names an experience no other problem gives; they are the first candidates to cut:\n\n" + ", ".join(flagged) + "\n")
    out(f"\nSeed-card lines in total: {seeds_total}.\n")

# 7 ── coverage map
cov = ROOT / "data/coverage.yaml"
if cov.exists():
    items = yaml.safe_load(cov.read_text())["items"]
    ladder_ids = {p.stem.split("-")[0] for p in (ROOT / "05-ladders").glob("L*.md")}
    c = collections.Counter()
    for it in items:
        where = it.get("where") or []
        if where:
            for w in where:
                if w not in pos and w not in ladder_ids: err(f"coverage {it['id']}: unknown location {w}")
            c["trunk" if any(w in pos for w in where) else "ladder"] += 1
        elif it.get("excluded"):
            c["excluded"] += 1
        else:
            err(f"coverage {it['id']} ({it['name']}): neither located nor excluded")
    out("## Coverage map\n")
    out(f"{len(items)} benchmark items: {c['trunk']} taught in the trunk, {c['ladder']} taught only in a Ladder, "
        f"{c['excluded']} deliberately excluded with a reason.\n")
    per = collections.Counter()
    for it in items:
        for w in it.get("where") or []:
            if w in pos: per[w] += 1
    zero = [u for u in ids if per[u] == 0]
    out("Benchmark items located per unit: " + ", ".join(f"{u} {per[u]}" for u in ids) + "\n")
    if zero: warn("units that no benchmark item points to: " + ", ".join(zero))

# 7b ── Ladders
LSECT = ["Where this goes", "Rungs", "Reading ladder", "Reproductions", "First open problems",
         "Frontier snapshot", "Durable and volatile", "Coverage owed"]
ladder_problems, ladder_rungs, ladder_files = 0, 0, 0
req = ROOT / "data/ladder_requirements.yaml"
owed = {l["id"]: [i["id"] for i in l["items"]] for l in yaml.safe_load(req.read_text())["ladders"]} if req.exists() else {}
for p in sorted((ROOT / "05-ladders").glob("L[0-9][0-9].md")):
    lid = p.stem
    if lid == "L00": continue
    ladder_files += 1
    text = p.read_text()
    for s in LSECT:
        if not re.search(rf"^## {re.escape(s)}", text, re.M): err(f"{lid}: section '{s}' missing")
    rungs = re.findall(r"^### (L\d\d-R\d+) — ", text, re.M)
    ladder_rungs += len(rungs)
    if not (3 <= len(rungs) <= 5): err(f"{lid}: {len(rungs)} rungs (rule: 3 to 5)")
    blocks = re.findall(r"```yaml\n(.*?)```", text, re.S)
    if len(blocks) < len(rungs): err(f"{lid}: fewer problem blocks than rungs")
    for b in blocks:
        try: pl = yaml.safe_load(b)
        except Exception as e: err(f"{lid}: a problems block does not parse: {str(e)[:80]}"); continue
        kinds = {q.get("kind") for q in pl}
        if not kinds & {"compute", "data"}: warn(f"{lid}: a rung has no compute or data problem")
        for q in pl:
            ladder_problems += 1
            if q.get("kind") not in kind_ids: err(f"{q.get('id')}: unknown kind {q.get('kind')}")
            for tt in q.get("techniques", []):
                if tt not in tech_ids: err(f"{q.get('id')}: unknown technique {tt}")
    for k in re.findall(r"\{\{R:([a-z0-9_]+)\}\}", text):
        used_keys[k].append(lid)
        if reg_keys and k not in reg_keys: err(f"{lid}: register key {k} not in register")
    co = re.search(r"^## Coverage owed\n(.*)", text, re.S | re.M)
    for bid in owed.get(lid, []):
        if not co or bid not in co.group(1): err(f"{lid}: owed benchmark item {bid} not accounted for")
    w = len(text.split())
    if w > 2100: warn(f"{lid}: {w} words (target under 1,900)")
if ladder_files:
    out("## Ladders\n")
    out(f"{ladder_files} Ladders, {ladder_rungs} rungs, {ladder_problems} rung problems. Every owed benchmark item is accounted for unless a failure above says otherwise.\n")

# 8 ── register keys unused
if reg_keys:
    out("## Frontier register\n")
    out(f"{len(reg_keys)} entries; {len(used_keys)} are cited by a trunk spec or a Ladder.\n")
    out("| Key | Cited by |")
    out("|---|---|")
    for k in sorted(used_keys): out(f"| `{k}` | {', '.join(sorted(set(used_keys[k])))} |")
    out("")

report = ["# Validation report", "", "Generated by `scripts/validate.py`. Do not edit by hand.", "",
          f"**Hard failures: {len(errors)}. Warnings: {len(warns)}.**", ""]
if errors: report += ["## Hard failures", ""] + [f"- {e}" for e in errors] + [""]
if warns: report += ["## Warnings", ""] + [f"- {w}" for w in warns] + [""]
report += lines
(ROOT / "08-quality/results/validation_report.md").write_text("\n".join(report) + "\n")
print(f"hard failures: {len(errors)}  warnings: {len(warns)}")
for e in errors[:60]: print("  FAIL", e)
for w in warns[:60]: print("  warn", w)
sys.exit(1 if errors else 0)
