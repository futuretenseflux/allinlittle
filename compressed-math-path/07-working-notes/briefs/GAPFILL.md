# Instructions for gap-fill helpers

The map of what must be learned (`02-map/items.tsv`, compiled from qualifying-exam syllabi) has
4,157 items. The trunk unit specs claim most of them in their `covers` lists. About 800 are
claimed by no trunk unit. Your job: for each unclaimed item in your areas, find out the truth
and record a disposition. This is the coverage audit of the plan, so be strict and honest.

## Read (one or two shell commands; do not re-read)
- `07-working-notes/briefs/HELPER_BRIEF.md` (levels L1, L2, L3)
- your unresolved lists: `07-working-notes/briefs/unresolved/<AREA>.tsv`
- `03-path/trunk-skeleton.md` (what each trunk unit contains)
- rung titles: `grep -h -E "^(id|title):" 04-units/rungs/*.md`
- the writers' notes on what they left unclaimed and why: `07-working-notes/notes/trunk_B*.md` section (a)
  (grep for your item ids rather than reading every note)
Then, to verify a candidate unit, grep its spec in `04-units/trunk/` or `04-units/rungs/` for the
relevant words. Do not edit any spec.

## For each item choose one status
- `trunk`: a trunk unit teaches it at the item's level, and simply failed to claim it. `where` =
  the unit id(s). Only if the spec's Beats or Problems clearly support it.
- `partial`: a trunk unit teaches it, but below the item's level (for example the item is L3 and
  the unit gives it at L2 or L1), or teaches only part of it. `where` = unit id(s); `reason` says
  what is missing.
- `ladder`: no trunk unit teaches it, but a rung does. `where` = rung id(s).
- `excluded`: taught nowhere in the plan. `reason` must be specific, in at most 15 words, for
  example: "school drill with no later use"; "specialist topic beyond qualifying level";
  "syllabus item from a single university, peripheral". For school items (area SCH) the
  `downstream` column is a guide.
- `hole`: taught nowhere, and you judge that it SHOULD be in the trunk (a standard examination
  item at L3 or L2 with frequency 3 or more). `where` = the unit where it would fit; `reason`
  says why it matters. Use this sparingly and seriously: these go to the orchestrator.

## Output
- `07-working-notes/briefs/dispositions/<AREA>.tsv` with header: id, status, where, reason (tab-separated; one row
  per item of the unresolved list, same order; check the row count).
- `07-working-notes/briefs/dispositions/<AREA>-notes.md`: counts by status, and the holes with one line each.

Return a summary of at most 80 words: counts by status per area, and the worst holes.
