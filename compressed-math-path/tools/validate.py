#!/usr/bin/env python3
"""Validate unit specs against the conventions.

Usage:
  python3 tools/validate.py                 # all trunk specs
  python3 tools/validate.py T05.01 T05.02   # only these units
  python3 tools/validate.py --quiet         # errors only

Checks, per spec: front matter, required headings, beat tags, problem line format, tag and
slug validity, map-item ids, agreement with the skeleton. Exit code 1 if any error.
"""
import re, sys, pathlib, yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import skeleton as sk

MOVES = sk.MOVES
INSTRUMENTS = ["number-lab", "plane-mapper", "stepper", "epsilon-game", "flow-field", "mode-bench",
               "sampler", "symmetry-table", "surface-workshop", "curve-plotter", "matrix-bench"]
KEYSTONES = ["pythagoras", "fta", "two-squares", "basel", "euler-char", "primes-infinite", "irrational",
             "brouwer", "gaussian", "reciprocity", "cayley", "heat", "isoperimetric"]
ROSETTA = [f"R{i}" for i in range(1, 15)]
ROLES = ["discover", "forge", "wield", "connect", "probe"]
KINDS = ["compute", "prove", "construct", "counterexample", "classify", "estimate", "algorithm",
         "model", "conjecture", "critique", "explain"]
HEADINGS = ["Purpose", "Reader arrives knowing", "Narrative arc", "Beats", "Problems", "Scales",
            "Diagrams and instruments", "Gate", "Leaves the reader with", "Removal test", "Builder notes"]
PROB_RE = re.compile(r"^\*\*P(\d+)\*\* \[(\w+) · (\w+) · tags: ([^\]]+)\] @beat-(\d+) — (.+)$")
BEAT_RE = re.compile(r"^(\d+)\. \[(NEW|MOVE:[A-Z-]+|TRANSFER:R\d+|RETURN:[a-z0-9-]+)\] (.+)$")


def load_items():
    items = {}
    lines = (ROOT / "02-map/items.tsv").read_text(encoding="utf-8").splitlines()
    hdr = lines[0].split("\t")
    for l in lines[1:]:
        d = dict(zip(hdr, l.split("\t")))
        items[d["id"]] = d
    return items


def split_spec(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, flags=re.S)
    if not m:
        return None, text
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        return {"_yaml_error": str(e).splitlines()[0]}, m.group(2)
    return fm, m.group(2)


def sections(body):
    out, cur = {}, None
    for line in body.splitlines():
        h = re.match(r"## (.+)", line)
        if h:
            cur = h.group(1).strip(); out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def parse_spec(path, items=None):
    """Return (frontmatter, sections, beats, problems, errors, warnings)."""
    errs, warns = [], []
    text = path.read_text(encoding="utf-8")
    fm, body = split_spec(text)
    if fm is None:
        return None, {}, [], [], ["no front matter"], []
    sec = sections(body)
    beats = []
    for line in sec.get("Beats", []):
        if not line.strip():
            continue
        m = BEAT_RE.match(line.strip())
        if m:
            beats.append({"n": int(m.group(1)), "tag": m.group(2), "text": m.group(3)})
        elif re.match(r"^\d+\.", line.strip()):
            errs.append(f"beat line without a valid tag: {line.strip()[:60]}")
    probs = []
    for line in sec.get("Problems", []):
        if not line.strip():
            continue
        if line.startswith("**P"):
            m = PROB_RE.match(line.strip())
            if not m:
                errs.append(f"problem line not in the required form: {line.strip()[:70]}")
                continue
            probs.append({"n": int(m.group(1)), "role": m.group(2), "kind": m.group(3),
                          "tags": [t.strip() for t in m.group(4).split(",")],
                          "beat": int(m.group(5)), "text": m.group(6)})
    return fm, sec, beats, probs, errs, warns


def check(path, units_by_id, order, items, cast):
    fm, sec, beats, probs, errs, warns = parse_spec(path, items)
    if fm is None:
        return errs, warns
    if "_yaml_error" in fm:
        return [f"front matter is not valid YAML: {fm['_yaml_error']} (quote the title in single quotes)"], warns
    uid = fm.get("id")
    for k in ["id", "title", "book", "hours", "requires", "moves_introduced", "moves_used", "cast",
              "instruments", "keystones", "rosetta", "covers"]:
        if k not in fm:
            errs.append(f"front matter lacks '{k}'")
    if not path.name.startswith(str(uid)):
        errs.append(f"file name does not start with id {uid}")
    skel = units_by_id.get(uid)
    if skel is None:
        errs.append(f"id {uid} is not in the skeleton")
    for r in fm.get("requires") or []:
        if r not in units_by_id:
            errs.append(f"requires unknown unit {r}")
        elif uid in order and order.index(r) >= order.index(uid):
            errs.append(f"requires {r}, which is not earlier in the path")
    for m in (fm.get("moves_introduced") or []) + (fm.get("moves_used") or []):
        if m not in MOVES:
            errs.append(f"unknown move {m}")
    for c in fm.get("cast") or []:
        if c not in cast:
            errs.append(f"unknown cast slug {c}")
    for i in fm.get("instruments") or []:
        if i not in INSTRUMENTS:
            errs.append(f"unknown instrument {i}")
    for k in fm.get("keystones") or []:
        if k not in KEYSTONES:
            errs.append(f"unknown keystone {k}")
    for r in fm.get("rosetta") or []:
        if r not in ROSETTA:
            errs.append(f"unknown rosetta id {r}")
    for c in fm.get("covers") or []:
        if c not in items:
            errs.append(f"covers unknown map item {c}")
    if not (fm.get("covers") or []):
        warns.append("covers is empty")
    if skel:
        if set(skel["requires"]) - set(fm.get("requires") or []):
            warns.append(f"skeleton prerequisites missing: {sorted(set(skel['requires']) - set(fm.get('requires') or []))}")
        if set(skel["moves_introduced"]) != set(fm.get("moves_introduced") or []):
            warns.append(f"moves_introduced differs from skeleton {skel['moves_introduced']}")
        if fm.get("hours") != skel["hours"]:
            warns.append(f"hours {fm.get('hours')} differs from skeleton {skel['hours']}")
    for h in HEADINGS:
        if h not in sec:
            errs.append(f"missing heading '## {h}'")
    if not 6 <= len(beats) <= 10:
        errs.append(f"{len(beats)} beats (need 6 to 10)")
    for b in beats:
        t = b["tag"]
        if t.startswith("MOVE:") and t[5:] not in MOVES:
            errs.append(f"beat {b['n']}: unknown move {t[5:]}")
        if t.startswith("TRANSFER:") and t[9:] not in ROSETTA:
            errs.append(f"beat {b['n']}: unknown rosetta {t[9:]}")
        if t.startswith("RETURN:") and t[7:] not in KEYSTONES and t[7:] not in cast:
            errs.append(f"beat {b['n']}: RETURN target {t[7:]} is neither keystone nor cast")
    if not 8 <= len(probs) <= 12:
        errs.append(f"{len(probs)} problems (need 8 to 12)")
    roles = [p["role"] for p in probs]
    for p in probs:
        if p["role"] not in ROLES:
            errs.append(f"P{p['n']}: unknown role {p['role']}")
        if p["kind"] not in KINDS:
            errs.append(f"P{p['n']}: unknown kind {p['kind']}")
        if "*Why:*" not in p["text"]:
            errs.append(f"P{p['n']}: no '*Why:*' clause")
        if beats and not 1 <= p["beat"] <= max(b["n"] for b in beats):
            errs.append(f"P{p['n']}: @beat-{p['beat']} out of range")
        for t in p["tags"]:
            if t in MOVES:
                continue
            if t not in items:
                errs.append(f"P{p['n']}: unknown tag {t}")
            elif items[t]["kind"] not in ("T", "P"):
                errs.append(f"P{p['n']}: tag {t} is a concept item; tags must be T or P items or moves")
    if probs:
        if roles.count("discover") < 1: warns.append("no discover problem")
        if roles.count("forge") < 2: warns.append("fewer than two forge problems")
        if roles.count("probe") < 1: warns.append("no probe problem")
        if roles.count("connect") < 1: warns.append("no connect problem")
    words = len(re.findall(r"\S+", path.read_text(encoding="utf-8").split("---", 2)[-1]))
    if words < 1000 or words > 1900:
        warns.append(f"{words} words (target 1,100 to 1,700)")
    return errs, warns


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    quiet = "--quiet" in sys.argv
    sk_items = sk.parse()
    units = [u for u in sk_items if "id" in u]
    by_id = {u["id"]: u for u in units}
    order = [u["id"] for u in units]
    items = load_items()
    cast = set(sk.cast_slugs())
    files = sorted((ROOT / "04-units/trunk").glob("T*.md"))
    if args:
        files = [f for f in files if any(f.name.startswith(a) for a in args)]
        missing = [a for a in args if not any(f.name.startswith(a) for f in files)]
        for a in missing:
            print(f"{a}: NO SPEC FILE FOUND")
    nerr = nwarn = 0
    for f in files:
        errs, warns = check(f, by_id, order, items, cast)
        nerr += len(errs); nwarn += len(warns)
        if errs or (warns and not quiet):
            print(f.name)
            for e in errs: print("   ERROR:", e)
            if not quiet:
                for w in warns: print("   warn: ", w)
    print(f"{len(files)} specs checked: {nerr} errors, {nwarn} warnings")
    sys.exit(1 if nerr else 0)


if __name__ == "__main__":
    main()
