---
id: A00
title: Make your own Ascent
leaves_after: [U44]
hours: 100
frontier_cards: []
as_of: 2026-12-09
---

# A00 · Make your own Ascent

The sixteen Ascents in this folder cover the subfields that held the most research activity at the plan date. A reader may want another: a narrower topic inside one of them, a field that did not exist when the plan was written, or an application area. This file is the procedure by which a builder constructs an Ascent for any subfield, to the same standard.

It is also the procedure by which the sixteen were made, and the one to follow when regenerating one.

## Inputs

- The subfield, in the reader's words.
- `03-path.md`, `06-builders-guide/conventions.md`, `02-map/map.csv`.
- A model with web and paper search.

## Procedure

**1. Fix the scope (30 minutes).** Write three sentences saying what the subfield studies and two saying what it leaves to its neighbours. Find the three venues or tracks where its papers appear and the two or three survey papers of the last three years. If no survey exists, say so; that changes step 3.

**2. Take stock of what the trunk already gives.** Filter `map.csv` to items in or near the subfield. For each, note where the trunk teaches it and at what depth. List the Keys that carry the most weight in this subfield. The output is the section "What the trunk already gave you". An Ascent that re-teaches trunk material has failed at compression.

**3. Find the gap.** From the surveys and from the method sections of ten recent papers, list every concept those papers assume that is neither in the map at derive, build or use depth nor explained in the papers themselves. Group the list. Those groups are the bridge units; there should be two or three. If there are more than four, the subfield is too broad for one Ascent: split it.

**4. Specify the bridge units.** Each follows the unit template in miniature: what it teaches with depths, two or three exercises on the Cast's worlds with atoms and compute tags, and its cards. Durable ideas only.

**5. Build the ladder.** Eight to ten papers. Rules:
- The bottom rung is the paper that opened the line of work, even if old.
- Each rung differs from the one below by a change the reader can state in Five Questions terms. If two candidate rungs moved the same answer the same way, keep the clearer paper.
- At least three rungs are from the last eighteen months; the top rung is from the last six.
- Prefer papers with released code and small-scale experiments.
- Every rung has a verified URL. Nothing enters the ladder from memory.
For each rung write what Moved and three questions: one on the method, one on the evidence, one asking what the reader would try next.

**6. Choose three reproductions.** From the ladder, pick results that can be reproduced at laptop or free-GPU scale. For each, state the scaled-down setting, what lesson survives the scaling and what does not. Run each once before specifying it; an unrun reproduction is a guess.

**7. Write extensions and first projects.** One extension per reproduction: change one thing, predict, run, report. Four to six first projects from the open problems named in surveys and in the "limitations" and "future work" sections of the top three rungs, each scoped to forty hours, each with a first experiment and a description of what a result would look like.

**8. Make the frontier card.** If no card in `07-frontier/cards/` covers the subfield, write one by the schema in `07-frontier/update-procedure.md`, including tripwires and refresh queries.

**9. Check.** Run `scripts/check.py`. Give the Ascent file to a fresh model with only `conventions.md` and `03-path.md` and ask: does any bridge unit teach something the trunk already teaches at depth; does any rung rely on a concept that neither the trunk nor a bridge unit supplies; can each reproduction run within its tag? Fix what it finds.

## What the reader does with an Ascent

In order: bridge units; the ladder from the bottom, filling a card for each rung; the three reproductions, each started after reading its rung; one extension; one first project, written up in four pages using the form taught in U44. The ladder is read actively: after each paper the reader states what Moved before looking at the Ascent's own answer.

## When the subfield is very new

If there is no survey and fewer than twenty papers, skip the bridge units, make the ladder from everything there is, and replace the three reproductions with one reproduction and two critiques. Say in the Scope section that the subfield is unsettled and that the ladder is likely to be replaced within a year.
