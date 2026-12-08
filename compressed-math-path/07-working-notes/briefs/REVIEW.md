# Instructions for spec reviewers (mathematical audit of a random sample)

A stratified random sample of 24 trunk unit specs (two per Book) is being audited to measure
the defect rate of the plan. You audit six of them. Your count is a measurement: do not
inflate it and do not go easy.

## Read (in one or two shell commands; do not re-read)
- `05-builders-guide/conventions.md` (levels, notation)
- `05-builders-guide/spec-template.md` (what a spec must contain)
- your six specs in `04-units/trunk/`
- for each of them, the skeleton entries of its prerequisite units in
  `03-path/trunk-skeleton.md` (to know what the reader has when the unit starts)

## For each spec, check
1. Every mathematical statement in Purpose, Beats, Leaves the reader with: definitions,
   theorem statements, kernels (is the kernel really the idea of the proof?).
2. Every problem: is it correct as posed; is it solvable with this unit plus its
   prerequisites; are stated answers and stated numerical data right? Work each problem far
   enough to be sure. Verify numbers by computation in the shell (python3, sympy if present).
3. Gate questions and any answers given.
4. Prerequisites: does the unit use anything no earlier unit teaches?

## Classify each defect
- `E1` false statement, or a stated answer that is wrong
- `E2` problem not solvable as posed, or needs material taught only later
- `E3` uses a notion that no earlier unit teaches (prerequisite violation)
- `E4` kernel that is wrong or would mislead
- `E5` minor: ambiguous or imprecise wording, harmless slip

## Fix
Correct every defect in the spec file itself with the smallest edit that makes it right. Keep the
template form (the validator must still pass: `python3 tools/validate.py <ids>`). Do not rewrite
for style.

## Log
Write `06-quality/review/<batch>.tsv` with header: unit, location, class, defect, fix
(one row per defect; location is like "beat 4" or "P7" or "gate 2"). If a spec has no defect,
write one row with class `none`. Also add at the end of the file nothing else.

Return a summary of at most 80 words: defects per class per unit.
