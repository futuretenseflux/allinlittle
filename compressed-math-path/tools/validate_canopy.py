#!/usr/bin/env python3
"""Validate canopy files: rung specs (04-units/rungs) and destination files (04-units/destinations).

Usage:
  python3 tools/validate_canopy.py            # everything
  python3 tools/validate_canopy.py S05 R-AG-01 D-AG
  python3 tools/validate_canopy.py --quiet    # errors only
"""
import re, sys, pathlib, yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import skeleton as sk
import validate as v

RUNG_HEADINGS = ["Purpose", "Reader arrives knowing", "Narrative arc", "Beats", "Problems",
                 "Leaves the reader with", "Removal test", "Builder notes"]
DEST_HEADINGS = ["Scope", "The ladder", "Frontier seed", "F1 Frontier map", "F2 Apprenticeship", "Honest notes"]


def canopy_skeleton():
    txt = (ROOT / "03-path/canopy-skeleton.md").read_text(encoding="utf-8")
    shared = {}
    for m in re.finditer(r"### (S\d\d) (.+)\n- hours: (\d+) \| requires: (.+?) \| used by: (.+)\n- content: (.+)", txt):
        shared[m.group(1)] = {"id": m.group(1), "title": m.group(2).strip(), "hours": int(m.group(3)),
                              "requires": re.findall(r"T\d\d\.\d\d|S\d\d", m.group(4)),
                              "used_by": re.findall(r"D-[A-Z]+", m.group(5)), "content": m.group(6).strip()}
    dests = {}
    for m in re.finditer(r"^\| (D-[A-Z]+) \| (.+?) \| (.+?) \| (.+?) \|$", txt, flags=re.M):
        dests[m.group(1)] = {"id": m.group(1), "field": m.group(2).strip(),
                             "shared": re.findall(r"S\d\d", m.group(3)), "topics": m.group(4).strip()}
    return shared, dests


def load(path):
    text = path.read_text(encoding="utf-8")
    fm, body = v.split_spec(text)
    return fm, v.sections(body), text


def all_rungs():
    out = {}
    for f in sorted((ROOT / "04-units/rungs").glob("*.md")):
        fm, sec, text = load(f)
        if fm and "id" in fm:
            out[fm["id"]] = (f, fm, sec, text)
    return out


def check_rung(f, fm, sec, text, shared, dests, trunk_ids, items, cast, rungs):
    errs, warns = [], []
    if fm is None:
        return ["no front matter"], warns
    if "_yaml_error" in fm:
        return [f"front matter is not valid YAML: {fm['_yaml_error']}"], warns
    rid = str(fm.get("id"))
    for k in ["id", "title", "kind", "hours", "requires", "destinations", "moves_used", "cast", "sources"]:
        if k not in fm:
            errs.append(f"front matter lacks '{k}'")
    if not re.fullmatch(r"S\d\d|R-[A-Z]+-\d\d", rid):
        errs.append(f"bad rung id {rid}")
    if not f.name.startswith(rid + "-"):
        errs.append(f"file name does not start with '{rid}-'")
    kind = fm.get("kind")
    if rid.startswith("S") and kind != "shared": errs.append("kind should be 'shared'")
    if rid.startswith("R-") and kind != "field": errs.append("kind should be 'field'")
    for r in fm.get("requires") or []:
        if re.fullmatch(r"T\d\d\.\d\d", str(r)):
            if r not in trunk_ids: errs.append(f"requires unknown trunk unit {r}")
        elif re.fullmatch(r"S\d\d", str(r)):
            if r not in shared: errs.append(f"requires unknown shared rung {r}")
        elif re.fullmatch(r"R-[A-Z]+-\d\d", str(r)):
            if r not in rungs: warns.append(f"requires field rung {r}, whose spec is not (yet) present")
        else:
            errs.append(f"requires has a bad id {r}")
    for d in fm.get("destinations") or []:
        if d not in dests: errs.append(f"unknown destination {d}")
    for m in fm.get("moves_used") or []:
        if m not in v.MOVES: errs.append(f"unknown move {m}")
    for c in fm.get("cast") or []:
        if c not in cast: errs.append(f"unknown cast slug {c}")
    if not (fm.get("sources") or []):
        errs.append("sources is empty")
    if rid in shared:
        s = shared[rid]
        if fm.get("hours") != s["hours"]: warns.append(f"hours {fm.get('hours')} differs from skeleton {s['hours']}")
        if set(s["requires"]) - set(fm.get("requires") or []):
            warns.append(f"skeleton prerequisites missing: {sorted(set(s['requires']) - set(fm.get('requires') or []))}")
        if set(s["used_by"]) - set(fm.get("destinations") or []):
            warns.append(f"skeleton destinations missing: {sorted(set(s['used_by']) - set(fm.get('destinations') or []))}")
    for h in RUNG_HEADINGS:
        if h not in sec: errs.append(f"missing heading '## {h}'")
    beats, probs = [], []
    for line in sec.get("Beats", []):
        m = v.BEAT_RE.match(line.strip())
        if m: beats.append(m)
        elif re.match(r"^\d+\.", line.strip()): errs.append(f"beat line without a valid tag: {line.strip()[:60]}")
    if not 5 <= len(beats) <= 8: errs.append(f"{len(beats)} beats (need 5 to 8)")
    for b in beats:
        t = b.group(2)
        if t.startswith("MOVE:") and t[5:] not in v.MOVES: errs.append(f"beat {b.group(1)}: unknown move {t[5:]}")
        if t.startswith("TRANSFER:") and t[9:] not in v.ROSETTA: errs.append(f"beat {b.group(1)}: unknown rosetta {t[9:]}")
        if t.startswith("RETURN:") and t[7:] not in v.KEYSTONES and t[7:] not in cast:
            errs.append(f"beat {b.group(1)}: RETURN target {t[7:]} is neither keystone nor cast")
    for line in sec.get("Problems", []):
        if line.startswith("**P"):
            m = v.PROB_RE.match(line.strip())
            if not m:
                errs.append(f"problem line not in the required form: {line.strip()[:70]}"); continue
            probs.append(m)
            if m.group(2) not in v.ROLES: errs.append(f"P{m.group(1)}: unknown role {m.group(2)}")
            if m.group(3) not in v.KINDS: errs.append(f"P{m.group(1)}: unknown kind {m.group(3)}")
            if "*Why:*" not in m.group(6): errs.append(f"P{m.group(1)}: no '*Why:*' clause")
            for t in [x.strip() for x in m.group(4).split(",")]:
                if t in v.MOVES: continue
                if t not in items: errs.append(f"P{m.group(1)}: unknown tag {t}")
                elif items[t]["kind"] not in ("T", "P"): errs.append(f"P{m.group(1)}: tag {t} is a concept item")
    if not 5 <= len(probs) <= 8: errs.append(f"{len(probs)} problems (need 5 to 8)")
    words = len(re.findall(r"\S+", text.split("---", 2)[-1]))
    if words < 400 or words > 1100: warns.append(f"{words} words (target 500 to 900)")
    return errs, warns


def check_dest(f, fm, sec, text, shared, dests, rungs):
    errs, warns = [], []
    if fm is None:
        return ["no front matter"], warns
    if "_yaml_error" in fm:
        return [f"front matter is not valid YAML: {fm['_yaml_error']}"], warns
    did = str(fm.get("id"))
    for k in ["id", "title", "arxiv", "msc", "ladder", "optional", "hours", "as_of"]:
        if k not in fm: errs.append(f"front matter lacks '{k}'")
    if did not in dests: errs.append(f"unknown destination id {did}")
    if not f.name.startswith(did + "-"): errs.append(f"file name does not start with '{did}-'")
    ladder = [str(x) for x in (fm.get("ladder") or [])]
    optional = [str(x) for x in (fm.get("optional") or [])]
    code = did[2:]
    if ladder[-2:] != ["F1", "F2"]: errs.append("ladder must end with F1, F2")
    seen = set()
    for x in ladder + optional:
        if x in ("F1", "F2"): continue
        if re.fullmatch(r"S\d\d", x):
            if x not in shared: errs.append(f"ladder has unknown shared rung {x}")
        elif re.fullmatch(r"R-[A-Z]+-\d\d", x):
            if x not in rungs: errs.append(f"ladder has field rung {x} with no spec file")
        else:
            errs.append(f"ladder has a bad id {x}")
    for x in ladder:
        if x in ("F1", "F2"): continue
        req = []
        if x in rungs: req = [str(r) for r in (rungs[x][1].get("requires") or [])]
        elif x in shared: req = shared[x]["requires"]
        for r in req:
            if r.startswith("T"): continue
            if r not in seen:
                errs.append(f"ladder: {x} requires {r}, which does not come earlier in the ladder")
        seen.add(x)
    own = [x for x in ladder if x.startswith("R-" + code + "-")]
    if not 3 <= len(own) <= 6: warns.append(f"{len(own)} field rungs of its own (expected 3 to 5)")
    for h in DEST_HEADINGS:
        if not any(k.startswith(h) for k in sec): errs.append(f"missing heading '## {h}...'")
    words = len(re.findall(r"\S+", text.split("---", 2)[-1]))
    if words < 800 or words > 2000: warns.append(f"{words} words (target 900 to 1,500)")
    return errs, warns


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    quiet = "--quiet" in sys.argv
    shared, dests = canopy_skeleton()
    trunk_ids = {u["id"] for u in sk.parse() if "id" in u}
    items = v.load_items()
    cast = set(sk.cast_slugs())
    rungs = all_rungs()
    nerr = nwarn = nfiles = 0
    def want(i): return not args or i in args
    for rid, (f, fm, sec, text) in rungs.items():
        if not want(rid): continue
        nfiles += 1
        errs, warns = check_rung(f, fm, sec, text, shared, dests, trunk_ids, items, cast, rungs)
        nerr += len(errs); nwarn += len(warns)
        if errs or (warns and not quiet):
            print(f.name)
            for e in errs: print("   ERROR:", e)
            if not quiet:
                for w in warns: print("   warn: ", w)
    for f in sorted((ROOT / "04-units/destinations").glob("*.md")):
        fm, sec, text = load(f)
        did = str((fm or {}).get("id"))
        if not want(did): continue
        nfiles += 1
        errs, warns = check_dest(f, fm, sec, text, shared, dests, rungs)
        nerr += len(errs); nwarn += len(warns)
        if errs or (warns and not quiet):
            print(f.name)
            for e in errs: print("   ERROR:", e)
            if not quiet:
                for w in warns: print("   warn: ", w)
    for a in args:
        if a not in rungs and not any(f.name.startswith(a + "-") for f in (ROOT / "04-units/destinations").glob("*.md")):
            print(f"{a}: NO FILE FOUND")
    if not args:
        missing = sorted(set(shared) - set(rungs))
        if missing: print("shared rungs without a spec:", " ".join(missing))
        have = {str((load(f)[0] or {}).get("id")) for f in (ROOT / "04-units/destinations").glob("*.md")}
        md = sorted(set(dests) - have)
        if md: print("destinations without a file:", " ".join(md))
    print(f"{nfiles} canopy files checked: {nerr} errors, {nwarn} warnings")
    sys.exit(1 if nerr else 0)


if __name__ == "__main__":
    main()
