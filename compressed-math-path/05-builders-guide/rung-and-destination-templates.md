# Templates for the canopy: rungs and destinations

## 1. Rung spec (shared rung `Snn` or field rung `R-XX-nn`)

A rung is a ladder unit of about 20 reader-hours. Its spec is shorter than a trunk spec
(500 to 900 words) because rung content leans on named sources that the builder consults.
Keep every heading exactly as below.

```
---
id: S05
title: 'Cohomology of schemes'
kind: shared            # shared | field
hours: 24
requires: [S04, S01]    # trunk units and rungs that must come first
destinations: [D-AG, D-NTA, D-AC]
moves_used: [OBSTRUCT, LOCALIZE, DUALIZE]
cast: [cubics, projective-plane]
sources: ['Hartshorne, Algebraic Geometry, ch. III', 'Vakil, The Rising Sea, part VI']
---
# S05 Cohomology of schemes

## Purpose
What the reader can do afterwards and which research literature this opens.

## Reader arrives knowing
- Three to six bullets, each naming the trunk unit or rung it comes from.

## Narrative arc
- Hook: ...
- Turn: ...
- Payoff: ...

## Beats
1. [NEW] ... (5 to 8 beats; the same four tags as trunk specs; levels marked; kernels for theorems proved)

## Problems
**P1** [forge · prove · tags: OBSTRUCT] @beat-2 — Statement sketch. *Why:* ...
(5 to 8 problems in the trunk line form. Tags are move names, or map-item ids where one fits.)

## Leaves the reader with
- Terms: ...
- Results: ... (with kernels)

## Removal test
If this rung were cut, which destinations lose what.

## Builder notes
Which source to follow for which beat; what to check against current literature at build time;
pitfalls.
```

Rules: follow `03-path/canopy-skeleton.md` for shared rungs. Use trunk moves, cast and
notation. `sources` must be real, standard and correctly cited; a builder will look them up.

## 2. Destination file (`D-XX`)

One file per research field. 900 to 1,500 words.

```
---
id: D-AG
title: 'Algebraic geometry'
arxiv: math.AG
msc: ['14']
ladder: [S01, S02, S03, S04, S05, R-AG-01, R-AG-02, S08, R-AG-03, R-AG-04, F1, F2]
optional: [S14, S16]
hours: 280
as_of: '2026-12'
---
# D-AG Algebraic geometry

## Scope
What the field studies, its main subfields, and its neighboring destinations.

## The ladder
An ordered list. For each rung: one line saying why it is there, and its hours. State which
trunk units a reader must have (for readers who skipped part of the trunk).

## Frontier seed
### Landmark results
Six to twelve results of roughly the last fifteen years. Each: what was proved in one or two
plain sentences, who, when, and a reference that was actually opened (arXiv id, DOI or URL).
### Active programs and open problems
Five to ten.
### On-ramps
Surveys, lecture notes and books that carry a reader from the rungs to the papers, each with a
full citation or URL.
### Where the field talks
arXiv listing, main journals, recurring conferences or seminars, problem lists.

## F1 Frontier map: instructions for this field
What the builder must search and cover when building the live frontier unit.

## F2 Apprenticeship: candidate papers and starter questions
Three to five papers chosen for being important, fairly self-contained and readable from this
ladder; for each, what the reader should reproduce. Then three to five starter research
exercises: small open-ended questions, variations or computations.

## Honest notes
What this ladder does not reach. What could not be verified.
```

Rules: every claim in the frontier seed must be checked against a source opened at the time of
writing; anything not checked is marked `[unverified]`. No invented references.
