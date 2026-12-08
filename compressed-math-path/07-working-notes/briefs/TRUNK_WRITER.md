# Instructions for trunk spec writers

You are drafting unit specs for the trunk of a compressed path through all of mathematics.
A spec is the complete instruction from which another model will later write the unit's actual
content (a 6,000 to 9,000 word chapter with problems woven in). You write the spec, not the content.

## Read first, in this order
1. `07-working-notes/briefs/HELPER_BRIEF.md`
2. `05-builders-guide/conventions.md`
3. `05-builders-guide/spec-template.md`
4. `01-strategy/moves.md`, `01-strategy/cast.md`, `01-strategy/rosetta.md`, `01-strategy/keystones.md`
5. `03-path/trunk-skeleton.md` in full, so that you know exactly what the reader has and has not
   met before each of your units, and what later units rely on yours for.
6. The exemplar spec `04-units/trunk/T01.07-clock-arithmetic.md`. Match its form, density and quality.
7. The map items for your areas: `02-map/items.tsv` (tab-separated; columns id, kind, area,
   subarea, name, detail, level, freq, downstream). Filter by the `area` column, for example
   `awk -F'\t' '$3=="ALG"' 02-map/items.tsv`. These lists were compiled from qualifying-exam
   syllabi and say what examinations expect. For area SCH, items with downstream = no are
   candidates for pruning: do not teach them unless the skeleton asks for them.

## What to write
One file per assigned unit at `04-units/trunk/<id>-<slug>.md`, where `<slug>` is the unit title
in lower case with hyphens (letters, digits and hyphens only), for example
`T05.08-galois-theory.md`. Follow the template exactly. 1,100 to 1,700 words per spec.

## Rules that matter most
1. **The skeleton is authoritative** for content, order, prerequisites, hours, moves and cast.
   `moves_introduced` must equal the skeleton's `moves+` line. Expand the skeleton; do not
   silently change it. If you believe it is wrong, follow it anyway and say so in your report.
2. **Respect what the reader knows.** A unit may use only what earlier units (in skeleton order)
   teach. Use a move by name only if an earlier unit, or this one, introduces it (see the
   `moves+` lines). A move's first appearance is a `[NEW]` beat.
3. **Beats.** 6 to 10, in teaching order, each beginning with exactly one tag:
   `[NEW]` (a genuinely new idea), `[MOVE:NAME]` (an instance of a known move: state the delta),
   `[TRANSFER:Rn]` (taught by a Rosetta dictionary), `[RETURN:slug]` (a keystone or cast member
   returning). Be honest: tag `[NEW]` only what cannot be had by a move or a transfer.
   Give a kernel of at most 25 words for every theorem proved at L3.
   If `keystones.md` or `rosetta.md` lists your unit, include the matching beat and front-matter entry.
4. **Problems.** 8 to 12, each on one line in exactly the template form, including the em dash
   and the `*Why:*` clause. Choose the smallest set that exercises every technique the unit
   teaches and carries the story: at least one `discover`, two `forge`, one `probe`, and one
   `connect` that reaches back to an earlier unit (name it). Make each problem concrete:
   specific numbers, functions, groups or spaces, so a builder does not have to choose the
   mathematics. Every problem must be correct and solvable with the unit plus its prerequisites.
   Tags are ids of T or P items from the map (they must exist; C items are not allowed as tags)
   and move names.
5. **Claim map items.** Go through your areas' lists item by item. Put in `covers` every item
   (C, T or P) that one of your units teaches to the item's level. Be accurate: claiming an item
   means a reader of that unit could answer an examination question on it at that level.
6. **Mathematics must be right.** State nothing you could not prove or cite. Mark statements
   given without proof with (L2) or (L1).
7. **Validate.** Run `python3 tools/validate.py <your unit ids>` from the project root. Fix every
   error. Fix warnings unless you have a reason not to (say why in your report).

## Report
Write `07-working-notes/notes/trunk_<batch>.md` containing:
- (a) map items in your areas that belong to the topics of your units but that you did not
  claim, each with a one-line reason (no room, belongs to a ladder, not worth teaching);
- (b) places where the skeleton seems wrong or the hours unrealistic, with a proposed fix;
- (c) mathematical points where you were unsure.

Then return to the orchestrator a summary of at most 120 words.
