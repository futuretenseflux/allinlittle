# Fix-up brief: close audited gaps in existing specs

Read `07-working-notes/briefs/HELPER_BRIEF.md` (rules) and `05-builders-guide/spec-template.md` (format) first.
Work economically: read each spec once, edit it in place with the smallest change that does
the job, validate, move on. Do not rewrite sections that are fine. Do not spawn agents.

For each unit in your list you are given what to add or raise. The skeleton
(`03-path/trunk-skeleton.md`, or `03-path/canopy-skeleton.md` for rungs) already carries the
new content sentence and the new hours; the spec must now teach it.

For each addition:
1. Put it in the beat where it belongs (extend a beat, or add one if the unit has fewer than
   10 beats; rungs: fewer than 8). State its level when it is not L3. An L3 result needs a
   proof kernel of at most 25 words in the beat.
2. Make sure at least one problem exercises it: change an existing problem or replace the
   weakest one (keep 8 to 12 problems; rungs 5 to 8). Check the mathematics of every problem
   you write: solve it. Tag it with the map item ids given.
3. Update "Leaves the reader with" (terms, results) and, if needed, "Reader arrives knowing".
4. Add the map item ids given to the `covers:` list in the front matter (one line, in place).
   Only add an id if the spec now teaches the item at the level stated in `02-map/items.tsv`
   (column 7); if you teach it one level lower, do not add it, and say so in your notes.
5. Keep the spec under 1,900 words after the front matter: tighten wording elsewhere if you
   must, but never delete a claimed item's teaching.
6. Do not change `hours:`; a script syncs hours from the skeleton.

Validate each file: `python3 tools/validate.py <unit id>` (rungs:
`python3 tools/validate_canopy.py`), and fix every error.

Write `07-working-notes/notes/fixup_<batch>.md`: per unit, what changed, ids newly claimed, ids NOT
claimed and why. Return a summary of at most 100 words.
