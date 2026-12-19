"""Check the RL plan or print one builder packet. Python 3.9+, standard library."""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(test, message):
    if not test:
        raise SystemExit(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check():
    outline = json.loads(read("../outline.json"))
    require(len(outline["books"]) == 6, "Expected six books")
    units, owners, projects, keys = {}, {}, {}, {}
    hours = words = 0
    for book, numeral in zip(outline["books"], "I II III IV V VI".split()):
        for chapter in book["chapters"]:
            uid = chapter["id"]
            require(uid == f"R{len(units)+1:02}", f"Order error at {uid}")
            raw = read(f"04-units/{uid}.md")
            meta = raw.split("\n---\n")[0].split("\nexercises:")[0]
            row = dict((key, json.loads(value)) for key, value in
                       (line.split(": ", 1) for line in meta.splitlines()[1:]))
            require(row["id"] == uid and row["title"] == chapter["title"]
                    and row["book"] == numeral, f"Outline mismatch at {uid}")
            for heading in ["Promise", "Reader on entry", "Story", "Must teach",
                            "Recognitions", "Exercises", "Pictures and instruments",
                            "Cards", "Traps", "Exit check", "Unlocks and removal test",
                            "Frontier slots"]:
                require(raw.count(f"## {heading}\n") == 1, f"{uid} missing {heading}")
            ancestors = set()
            for parent in row["prereqs"]:
                require(parent in units, f"{uid} needs {parent} earlier")
                ancestors.update(units[parent]["ancestors"] | {parent})
            row["ancestors"] = ancestors
            for key in row["keys_recognised"]:
                require(keys.get(key) in ancestors, f"{uid} cannot assume {key}")
            for field, table in [("covers", owners), ("keys_taught", keys), ("projects", projects)]:
                for code in row[field]:
                    require(code not in table, f"Duplicate {code}")
                    table[code] = uid
            require(re.findall(r"^- (P\d+) ·", raw, re.M) == row["projects"],
                    f"{uid} project briefs disagree")
            for card in row["frontier_cards"]:
                require(uid in read(f"07-frontier/cards/{card}.md").splitlines()[3],
                        f"{card} does not cover {uid}")
            hours += row["hours"]
            words += row["core_words"]
            units[uid] = row
    require((len(units), hours, words) == (24, 285, 66000), "Review path totals")
    require(set(keys) == {f"B{i:02}" for i in range(1, 13)}, "Missing Key")
    require(set(projects) == {f"P{i:02}" for i in range(1, 66)}, "Check project IDs")
    with (ROOT / "02-map/map.csv").open(encoding="utf-8", newline="") as f:
        inventory = list(csv.DictReader(f))
    require([r["item_id"] for r in inventory] == [f"S{i:03}" for i in range(1, 170)],
            "Missing or unordered source IDs")
    require(owners == {r["item_id"]: r["where"] for r in inventory[:163]},
            "Map and specs disagree")
    require(all(r["where"] == "references" for r in inventory[163:]), "Reading group missing")
    for f in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)# ]+)", f.read_text(encoding="utf-8")):
            if not link.startswith(("https:", "http:")):
                require((f.parent / link).exists(), f"Missing {link} in {f}")
    return units, inventory


def packet(uid, units, inventory):
    require(uid in units, "Choose R01 to R24")
    unit = units[uid]
    print(f"# Builder packet · {uid}\n\n## Earlier knowledge")
    for key in sorted(unit["ancestors"]):
        prior = units[key]
        print("-", key, prior["title"], *prior["bench_adds"], "·", *prior["introduces"])
    print("\n## Assigned map items")
    for item in inventory:
        if item["where"] == uid:
            print("-", item["item_id"], item["item"])
    paths = [f"04-units/{uid}.md", "01-strategy.md", "02-map/README.md",
             "02-map/references.md", "../../../AUTHORING.md",
             "06-builders-guide/README.md", "06-builders-guide/conventions.md",
             "06-builders-guide/voice.md", "08-quality/checks.md",
             "08-quality/readability-test.md"]
    if unit["frontier_cards"]:
        paths.append("07-frontier/update-procedure.md")
        paths.extend(f"07-frontier/cards/{c}.md" for c in unit["frontier_cards"])
    for path in paths:
        print(f"\n\n<!-- {path} -->\n\n{read(path)}")


if __name__ == "__main__":
    units, inventory = check()
    if len(sys.argv) == 1:
        print("OK: 24 units, 12 Keys, 163 topics, 6 reading groups, 65 projects, 285 hours, 66,000 core words")
    else:
        packet(sys.argv[1], units, inventory)
