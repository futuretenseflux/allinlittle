#!/usr/bin/env python3
"""Keep the skeleton, the specs and the strategy cards consistent.

Rules of authority:
  hours and content      -> the skeleton (03-path/trunk-skeleton.md) decides; specs are updated.
  requires, moves, cast  -> the spec decides (it was written with the full unit in view);
                            the skeleton lines are rewritten from the spec.
  cast debuts, Rosetta unit lists -> recomputed from the specs.

Usage: python3 tools/sync.py [--dry]
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import registry as R
import validate as v

DRY = "--dry" in sys.argv


def main():
    reg = R.load_registry()
    U, order = reg["units"], reg["order"]
    skp = ROOT / "03-path/trunk-skeleton.md"
    s = skp.read_text(encoding="utf-8")
    nh = ns = 0
    for uid in order:
        u = U[uid]
        if not u["has_spec"]:
            continue
        # 1. hours: skeleton -> spec
        if u.get("spec_hours") != u["hours"]:
            f = ROOT / u["file"]; t = f.read_text(encoding="utf-8")
            t2 = re.sub(r"(?m)^hours: .*$", f"hours: {u['hours']}", t, count=1)
            if t2 != t:
                nh += 1
                if not DRY: f.write_text(t2, encoding="utf-8")
        # 2. requires, moves, cast: spec -> skeleton
        m = re.search(rf"(### {re.escape(uid)} .+\n)- hours: (\d+) \| requires: (.+)\n- moves\+: (.+?) \| moves: (.+)\n- cast: (.+)\n", s)
        if not m:
            print("skeleton entry not found for", uid); continue
        req = ", ".join(u["requires"]) or "none"
        mi = ", ".join(u["moves_introduced"]) or "none"
        mu = ", ".join(x for x in u["moves_used"] if x not in u["moves_introduced"]) or "none"
        if uid == "T12.05": mu = "all twenty-four, in review"
        cast = ", ".join(u["cast"]) or "none"
        if uid == "T12.05": cast = "all, in review"
        new = f"{m.group(1)}- hours: {m.group(2)} | requires: {req}\n- moves+: {mi} | moves: {mu}\n- cast: {cast}\n"
        if new != m.group(0):
            ns += 1
            s = s[:m.start()] + new + s[m.end():]
    if not DRY: skp.write_text(s, encoding="utf-8")
    print(f"spec hours updated: {nh}; skeleton entries rewritten: {ns}")

    # 3. cast debuts
    reg = R.load_registry() if not DRY else reg
    U = reg["units"]
    cp = ROOT / "01-strategy/cast.md"; c = cp.read_text(encoding="utf-8"); nd = 0
    def fix(m):
        nonlocal nd
        slug = m.group(1)
        first = next((uid for uid in order if slug in U[uid]["cast"]), None)
        if first and first != m.group(3):
            nd += 1
            return f"| `{slug}` |{m.group(2)}| {first} |"
        return m.group(0)
    c2 = re.sub(r"\| `([a-z0-9-]+)` \|(.+?)\| (T\d\d\.\d\d) \|", fix, c)
    if not DRY: cp.write_text(c2, encoding="utf-8")
    print(f"cast debuts corrected: {nd}")

    # 4. Rosetta unit lists
    rp = ROOT / "01-strategy/rosetta.md"; r = rp.read_text(encoding="utf-8"); nr = 0
    out = []
    for line in r.splitlines():
        m = re.match(r"^\| (R\d+) \|(.+)\|([^|]*)\|$", line)
        if m:
            rid = m.group(1)
            us = [uid for uid in order if rid in U[uid]["rosetta"]]
            if us:
                new = f"| {rid} |{m.group(2)}| {', '.join(us)} |"
                if new != line: nr += 1
                line = new
        out.append(line)
    if not DRY: rp.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Rosetta unit lists rewritten: {nr}")

    # 5. keystones: report returns present in specs but not mentioned in keystones.md
    k = (ROOT / "01-strategy/keystones.md").read_text(encoding="utf-8")
    for key in v.KEYSTONES:
        row = next((l for l in k.splitlines() if l.startswith(f"| `{key}`")), "")
        for uid in order:
            if key in U[uid]["keystones"] and uid not in row:
                print(f"keystone {key}: spec {uid} returns it but keystones.md does not list it")
        for uid in re.findall(r"T\d\d\.\d\d", row):
            if uid in U and U[uid]["has_spec"] and key not in U[uid]["keystones"]:
                print(f"keystone {key}: keystones.md lists {uid} but its spec does not declare it")


def sync_canopy():
    """Shared rungs: rewrite 'requires' and 'used by' in the canopy skeleton from the rung specs
    and from the ladders of the destination files."""
    reg = R.load_registry(); U, D = reg["units"], reg["destinations"]
    cp = ROOT / "03-path/canopy-skeleton.md"; c = cp.read_text(encoding="utf-8"); n = 0
    def fix(m):
        nonlocal n
        sid = m.group(1); u = U.get(sid)
        if not u or not u["has_spec"]:
            return m.group(0)
        users = sorted(d for d, x in D.items() if sid in x.get("ladder", []) + x.get("optional", []))
        new = f"### {sid} {m.group(2)}\n- hours: {u['hours']} | requires: {', '.join(u['requires'])} | used by: {', '.join(users) or 'none'}"
        if new != m.group(0): n += 1
        return new
    c2 = re.sub(r"### (S\d\d) (.+)\n- hours: \d+ \| requires: .+? \| used by: .+", fix, c)
    if not DRY: cp.write_text(c2, encoding="utf-8")
    print(f"canopy skeleton: shared-rung entries rewritten: {n}")


if __name__ == "__main__":
    main()
    sync_canopy()
