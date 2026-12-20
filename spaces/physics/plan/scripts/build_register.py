#!/usr/bin/env python3
"""Rebuild 07-frontier/register.yaml from the 'Register entries' block of every snapshot in
07-frontier/snapshots/. The blocks are parsed leniently (values may contain colons).
Run after any snapshot is refreshed:  python3 scripts/build_register.py"""
import re, yaml, pathlib, collections, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
FIELDS = ["key", "claim", "as_of", "source", "url", "volatility", "verified_by_search"]
entries = []
for f in sorted((ROOT / "07-frontier/snapshots").glob("*.md")):
    m = re.search(r"## Register entries.*?```yaml\n(.*?)```", f.read_text(), re.S)
    if not m: print("no register block in", f.name); continue
    cur, last = None, None
    for line in m.group(1).splitlines():
        s = line.strip()
        if not s or s.startswith("#"): continue
        mm = re.match(r"^(?:-\s+)?(" + "|".join(FIELDS) + r"):\s*(.*)$", s)
        if mm:
            k, v = mm.group(1), mm.group(2).strip()
            if s.startswith("-") or (k == "key" and cur is not None and "key" in cur):
                if cur: entries.append(cur)
                cur = {"snapshot": f.stem}
            if cur is None: cur = {"snapshot": f.stem}
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"": v = v[1:-1]
            if k == "verified_by_search": v = v.lower().startswith("true")
            cur[k] = v; last = k
        elif cur is not None and last:
            cur[last] = f"{cur[last]} {s}".replace(">- ", "").replace("> ", "").strip()
    if cur: entries.append(cur)
for e in entries:
    for k in ("claim", "source"):
        if isinstance(e.get(k), str): e[k] = re.sub(r"^[>|]-?\s*", "", e[k]).strip()
    e["as_of"] = str(e.get("as_of", ""))
keys = [e["key"] for e in entries]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
bad = [e["key"] for e in entries if not all(k in e for k in FIELDS)]
if bad: print("entries with missing fields:", bad)
yaml.safe_dump({"compiled": str(datetime.date.today()), "entries": entries},
               open(ROOT / "07-frontier/register.yaml", "w"), sort_keys=False, allow_unicode=True, width=1000)
c = collections.Counter(e["snapshot"] for e in entries)
print(len(entries), "entries;", sum(1 for e in entries if e["verified_by_search"]), "verified by search;",
      dict(collections.Counter(e.get("volatility") for e in entries)))
print(dict(c))
