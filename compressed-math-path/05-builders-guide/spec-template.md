# Unit spec template (trunk)

A spec is the complete instruction for one unit. A builder who sees only the spec, the
conventions and the strategy cards must be able to build the unit. Target length: 1,100 to 1,700
words after the front matter (the exemplar `04-units/trunk/T01.07-clock-arithmetic.md` is about 1,500). Keep every heading exactly as below; scripts parse them.

```
---
id: T05.08
title: 'Galois theory'
book: 5
hours: 12
requires: [T05.06, T05.02]
moves_introduced: []
moves_used: [SYMMETRIZE, DUALIZE, TRANSLATE]
cast: [roots-of-unity, small-groups, finite-fields]
instruments: [symmetry-table]
keystones: []
rosetta: [R5]
covers: [ALG-C-101, ALG-C-102, ALG-T-020, ALG-P-015]
---
# T05.08 Galois theory

## Purpose
Two or three sentences: what the reader can do afterwards, and what this unlocks.

## Reader arrives knowing
- Four to eight bullets in plain words, each with the unit it comes from.
- Enough that a builder who sees only this spec knows what may be assumed.

## Narrative arc
- Hook: the opening scene or question.
- Stakes: why it matters for the Book's driving question.
- Turn: the one idea on which the unit pivots.
- Payoff: what the reader can now see or do.
- Cliffhanger: the question that leads to the next unit.

## Beats
1. [NEW] One beat per line. Say what is taught; add (L2) or (L1) if below L3. For a proved theorem add "Kernel: ..." in at most 25 words.
2. [MOVE:GLUE] A beat that is an instance of a move: say what the delta is.
3. [TRANSFER:R5] A beat taught by dictionary.
4. [RETURN:basel] A beat that revisits a keystone or a cast member's arc.
(6 to 10 beats, in order. Every beat carries exactly one of the four tags.)

## Problems
**P1** [discover · conjecture · tags: ALG-T-020, SYMMETRIZE] @beat-1 — Statement sketch in one or two sentences. *Why:* what it unlocks.
**P2** [forge · prove · tags: ALG-P-015] @beat-3 — ... *Why:* ...
(8 to 12 problems, one per line, in exactly this form.
 role: discover | forge | wield | connect | probe
 kind: compute | prove | construct | counterexample | classify | estimate | algorithm | model | conjecture | critique | explain
 tags: map-item ids of kind T or P, and move names; at least one tag.
 @beat-N says where in the story the problem sits.)

## Scales
Skill and gate, or "none".

## Diagrams and instruments
- diagram: what it shows, and why words are not enough.
- instrument `symmetry-table`, preset "Galois group of x^4-2 acting on roots": what the reader does with it.

## Gate
1. Three to five short questions. A reader who can answer all may skip the unit.

## Leaves the reader with
- Terms: ...
- Notation: ...
- Results: name, then its kernel, for each L3 theorem.

## Removal test
One or two sentences: if this unit were cut, what would be lost (map items, later units).

## Builder notes
Pitfalls; what not to include; constraints from the conventions that bite here.
```

## Rules for filling it in

0. **Front matter is YAML.** Put the title in single quotes. Lists use the form `[a, b, c]`.

1. **Follow the skeleton.** `03-path/trunk-skeleton.md` fixes the unit's content, order,
   prerequisites, moves and cast. Expand it; do not silently change it. If you think it is
   wrong, do it the skeleton's way and say so in your report.
2. **Claim map items.** `covers` lists every item in `02-map/items.tsv` that this unit teaches
   to that item's level. Use the map as a checklist of what examinations expect. An item that
   belongs to your unit's topic but is not in the skeleton entry: include it if it fits the
   hours; otherwise leave it unclaimed and mention it in your report.
3. **Problems are chosen, not collected.** Choose the smallest set that (a) exercises every
   technique the unit teaches, (b) carries the story (at least one `discover` and two `forge`),
   (c) contains one `connect` problem reaching back at least one Book where possible, and
   (d) contains one `probe`. Prefer a problem that does several of these at once. Sketch each
   precisely enough that a builder can write it out without choosing the mathematics.
4. **Mathematics must be right.** Do not state a theorem you could not prove or cite. Mark
   anything stated without proof with its level.
5. **Plain words.** The spec is read by a builder, not the reader, but write it so that a
   mathematician who has never seen this project understands every line.
