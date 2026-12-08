#!/usr/bin/env python3
"""Generate 04-units/gauntlets.md: optional examination practice after each Book.

The protocol text is fixed here; the list of problem types per Book is collected from the map
items of kind P that the Book's units claim.

Usage: python3 tools/gauntlets.py
"""
import collections, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import registry as R
import validate as v

TEXT = """# Gauntlets: optional examination practice

The trunk's problems give the reader experience of every technique once or twice. That is
enough to understand and to use; it is not enough to perform at speed under examination
conditions. No verified source says how much practice such fluency needs
(`01-strategy/evidence/learning-science.md`, section 9), so the plan does not guess. It
provides a procedure that stops when the reader is ready.

## Who needs a gauntlet
A reader who wants to sit a qualifying examination, or who wants proof to themselves that a
Book has been mastered. A reader who wants working knowledge may skip every gauntlet.

## Procedure (for the builder, at the end of a Book)
1. Take the problem types listed below for the Book. They are the map's items of kind P that
   the Book's units claim: the recurring tasks of real qualifying examinations.
2. Generate a paper: six problems, each of a different type, chosen so that across papers every
   type appears. Each problem is new: not one of the unit problems, and not copied from a
   published examination. State a time limit of three hours.
3. The reader sits the paper closed-book. The builder marks it as an examiner would: a full
   solution earns the mark; a correct idea badly executed earns half.
4. For each problem missed, the builder names the technique, points to the unit and beat where
   it was taught, and sets two further problems of the same type for the next day.
5. Repeat with a fresh paper after at least two days (spacing matters more than volume).
   Stop when two consecutive papers score at least four out of six.

## What a gauntlet is not
It adds no new content, and nothing later in the path depends on it. It is practice, kept out
of the minimal problem set on purpose and offered separately on purpose.

## Problem types by Book
"""


def main():
    reg = R.load_registry(); U = reg["units"]; items = v.load_items()
    out = [TEXT]
    for b, info in reg["books"].items():
        ptypes = collections.OrderedDict()
        for uid in reg["order"]:
            if U[uid]["book"] != b: continue
            for c in U[uid]["covers"]:
                if items[c]["kind"] == "P":
                    ptypes.setdefault(c, []).append(uid)
        out.append(f"### Book {b}. {info['title']} ({len(ptypes)} problem types)\n")
        if not ptypes:
            out.append("(none claimed)\n"); continue
        out.append("| Type | Task | Level | Taught in |\n|---|---|---|---|")
        for c, us in ptypes.items():
            out.append(f"| {c} | {items[c]['name']} | {items[c]['level']} | {' '.join(us)} |")
        out.append("")
    (ROOT / "04-units/gauntlets.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("gauntlets written")


if __name__ == "__main__":
    main()
