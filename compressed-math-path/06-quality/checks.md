# Quality checks: what was tested and what was found

The request asked that "optimal" be checkable: coverage, minimality, stated criteria, a
readability test, honest weaknesses. This document reports each test, its numbers, and where
to rerun or inspect it. Criteria and trade-offs are in `01-strategy/strategy.md` sections 1
and 5; weaknesses in `weaknesses.md`. Numbers computed by script come from
`reports/structure-report.md`; numbers from experiments come from
`experiments/quality-stats.txt` and `experiments/e1-agreement.txt`.

Every test here used language models as helpers. What that can and cannot show is the first
entry in `weaknesses.md`.

| # | Test | Verdict |
|---|---|---|
| 1 | Coverage of an external map | passed: every item traced or excluded with a reason |
| 2 | Minimality: removal test on units and problems | applied: 1 unit fails and is kept by decision; 32 problems cut |
| 3 | Held-out test on real examination problems | 82% fully covered; logic weak |
| 4 | Buildability and readability: three pilot units | built and mathematically sound; did not pass the cold-reader mark; guide revised |
| 5 | Are the moves reproducible categories? (E1) | moderate agreement |
| 6 | Do the moves shorten explanations? (E2) | no |
| 7 | Are the specs correct? Review of 24 | about one defect per spec; fixed |
| 8 | Form: validators over all files | 0 errors |

## 1. Coverage

**Method.** A map of 4,157 syllabus items was compiled before any unit was designed
(`02-map/`). Each unit spec lists the items it teaches at level. A script matches the two;
every unmatched item (813 after the first drafts) was audited by a helper against the specs
and given a status with a reason.

**Result.**

| Status | Items | Share |
|---|---|---|
| taught in the trunk at level | 3,584 | 86.2% |
| taught in the trunk one level lower | 222 | 5.3% |
| taught in a ladder rung | 216 | 5.2% |
| excluded, reason recorded | 135 | 3.2% |

Of the 2,107 items at the top level (L3), 2,032 are taught at L3 in the trunk and none is
excluded. The audit found 38 holes; all were repaired or decided (`02-map/map.md`, section 2).
Against the Mathematics Subject Classification, 55 of 63 two-digit classes are taught in the
trunk or a ladder, 3 are only pointed to, 5 are excluded as non-mathematical.

**Order.** No unit requires a later unit. Nine units used a move whose first unit was not
among their prerequisites; the registry now adds those as implied prerequisites.

**Limits.** The map was compiled by helpers from syllabus pages, often from summaries of them.
The claim "taught at level" is the spec writer's, checked by audit only for the 813 hard
cases and the 24 reviewed specs.

## 2. Minimality

**Units.** For each unit the script lists the map items only it teaches and the units that
need it (`reports/removal-units.tsv`). One unit has neither: T12.05, the closing unit (8 h).
It is kept by decision and flagged for the owner. The weakest other units still hold 2 to 4
items found nowhere else and have dependents.

**Problems.** 1,410 problems were written for the trunk. The removal rule
(`tools/prune_problems.py`): cut an application problem if every technique it is tagged with
is exercised by at least three other problems, its beat keeps another problem, no other line
refers to it, and its unit keeps at least nine. **32 were cut** and moved to
`04-units/reserve-problems.md`. 1,378 remain, 10.9 per unit: 130 that make the reader need an
idea, 399 that build a piece of the theory, 559 that apply it, 142 that reach back to earlier
units, 148 that probe where a theorem fails.

**Technique cover.** Of 1,057 technique and problem-type items claimed by the trunk, 1,056 are
now exercised by a tagged problem (54 were not at first count; see `02-map/map.md`).
524 are exercised exactly once: the set is close to a minimal cover, which is the intent and
also a risk (`weaknesses.md`, 9).

**Composition.** 39% of the trunk's 1,135 beats introduce a new idea; 45% apply a named move
to a new object; 5% are taught through a dictionary; 12% are returns of a keystone theorem
or a recurring object. From Book 5 on, about one beat in three is new.

## 3. Held-out test: real qualifying-examination problems

**Method.** The map came from syllabi. To test the finish line independently, helpers fetched
published past qualifying and preliminary examination papers (84 papers from
about 27 universities) and took the problems numbered 1, 3 and 5 from each
paper, a rule fixed in advance, **before reading any unit spec**. Each problem was then
judged against the Book compendia: *covered* (every ingredient taught at L2 or L3 and the
main technique at L3), *partial*, or *not covered*. Problem texts are not reproduced; the
files hold a short paraphrase and the source (`qual-test/`).

**Result** (235 problems, all from fetched papers):

| Area | Problems | Covered | Partial | Not covered |
|---|---|---|---|---|
| Algebra | 30 | 26 | 4 | 0 |
| Real analysis | 30 | 29 | 1 | 0 |
| Complex analysis | 20 | 19 | 1 | 0 |
| Topology and geometry | 30 | 25 | 5 | 0 |
| Probability | 30 | 26 | 2 | 2 |
| Differential equations | 30 | 23 | 6 | 1 |
| Numerical analysis | 20 | 15 | 4 | 1 |
| Combinatorics | 15 | 11 | 3 | 1 |
| Number theory | 15 | 14 | 1 | 0 |
| Logic | 15 | 5 | 3 | 7 |
| **All** | **235** | **193 (82%)** | **30 (13%)** | **12 (5%)** |

**What was done with it.** The test and the coverage audit pointed at the same holes; the
repairs (fundamental group of a topological group, Hurewicz and Whitehead, types and omitting
types, automata, first-order nonlinear equations and others) are in the specs now. The
problems not fully covered in logic and differential equations were re-judged after the
repairs: logic moved from 5 to 7 covered of 15; differential equations did not move
(`qual-test/LOGIC-rejudged.tsv`, `DE-rejudged.tsv`). The table above is the before-repair
result, which is the honest one to quote.

**Limits.** "Covered" means the tools are taught, not that a reader would finish in
examination time. The fetch tool returns summaries of pages, so some paraphrases may be
slightly off. The number-theory sample is easy (few departments publish written papers);
only one of the 30 topology and geometry problems was Riemannian. Samples of 15 are small.

## 4. Buildability and readability: three pilot units

**Method.** Three units were built from their briefs alone by the intended builder models:
T01.07 Clock arithmetic and T04.04 The derivative as best linear approximation (Sonnet), and
T07.03 Loops, lifts and coverings (Opus). Each builder also reported every place the spec or
guide forced a guess. Then, for each unit, a fresh Sonnet audited the mathematics, the
fidelity to the spec and the style, and a fresh Haiku read the unit cold with only the
reader's stated prior knowledge (`readability-test.md`), logging every stuck point and
attempting every problem. Outputs: `pilot/<unit>/unit.md`, `builder-notes.md`, `audit.md`,
`cold-reader.md`. (The T07.03 builder was cut off after finishing the unit text: that unit has no
solutions file and no builder notes.)

**Result.**

| Unit | Words | Math errors (serious / minor) | Spec misses | Style (of 5) | Stuck points per 1,000 words | Problems solved by cold reader | Pass mark |
|---|---|---|---|---|---|---|---|
| T01.07 | 8,390 | 0 / 3 | 1 | 4 | 1.79 | 10 of 11 | not met |
| T04.04 | 7,611 | 0 / 4 | 3 | 4 | 2.89 | 15 of 15 | not met |
| T07.03 | 10,998 | 0 / 5 | 3 | 4 | 1.46 | 11 of 11 | not met |

The pass mark is strict: no false statement, no term used before it is explained, at most two
stuck points per 1,000 words, every problem solvable.

**What went wrong, and what was changed.**

| Finding | Cause | Change made |
|---|---|---|
| The label "Kernel:" confused readers (it is also the kernel of a linear map) and read as a refrain | the plan's own word leaked into the text | style guide rule 6: the reader sees "In one line: ..."; vary the restatement |
| Scales missing from the unit; gate placement unclear | layout never specified | build procedure Step 3 fixes the layout |
| Theorems that are also problems: proved in the text or not? | no rule | build procedure: pose, then state and prove |
| Instrument presets invented; one instrument could not do what a problem asked | brief lacked the instrument file | brief prints it; capability added |
| Recipes for earlier moves improvised | brief listed only the unit's own moves | brief lists every move the reader holds |
| A wrong pair of signs in a problem; no convention for iterated partial derivatives | spec error, missing convention | spec fixed; convention added |
| Two false statements (a missing continuity hypothesis in T04.04; a wrong "only if" about universal covers in T07.03) and several skipped steps | builder errors not caught by self-check or by the audit | none; the cold reader caught both, which is why Step 5 is kept as well as Step 6 |
| Gate questions counted as "undefined terms"; distant prerequisites logged as unknown | test design | readability test: gate excluded; full reader state required |
| T07.03 ran to about 11,000 words against a target of 6,000 to 9,000 | a 14-hour unit with 10 beats | open: either the target or the unit must give |

The full list is `spec-issues.md` (18 entries: 11 fixed by rule or tool, 6 left for the
specs' next revision, 1 not a defect).

**What this shows.** A model can build a mathematically sound unit of the intended length and
voice from a spec alone, and the audit and cold-reader steps do find real defects. It does
not show that a unit passes after the fixes: the pilots were not rebuilt with the revised
guide. That is the first thing to do next.

## 5. Experiment E1: are "moves" reproducible categories?

**Method.** 238 concept items were sampled from the map, 14 from each area (seed 20261208).
Three models (Opus, Sonnet, Haiku), each with the move cards and no contact with one another,
labeled every item NEW, MOVE (naming the move) or TRANSFER (naming the dictionary)
(`experiments/e1-*.tsv`, brief in `experiments/e1-rater-brief.md`).

**Result.**

| Measure | Value |
|---|---|
| Items called NEW by each rater | 18%, 21%, 16% |
| Three-way type, all raters agree | 166 of 238 (70%) |
| Fleiss kappa, three-way type | 0.47 |
| Cohen kappa, pairs | 0.45 to 0.52 |
| Same main move, pairs, when both say MOVE | 66% to 77% (kappa 0.65 to 0.76) |
| Main or second move in common, pairs | 88% to 93% |
| All three name the same main move, when all say MOVE | 87 of 145 (60%) |
| Moves used at least once | all 24 |

**Reading.** Agreement is moderate on whether something is new, and substantial on which move
it is once two raters agree it is one. The moves are usable labels, not sharp categories. The
headline "about four fifths of concepts are known moves on new objects" holds for all three
raters but with a spread of five points.

**Limits.** Raters were models of one family and may share habits. An item can honestly be two
moves at once; the second-choice agreement suggests this is the main source of disagreement.

## 6. Experiment E2: do moves shorten explanations?

**Method.** From the E1 sample, 20 items where all three raters named the same move, spread
over 20 different moves, and 3 dictionary items, all taught in the trunk. Writer A (Sonnet,
shown nothing of the plan) wrote the shortest explanation sufficient for a strong reader who
has not seen the result. Writer B (Sonnet, holding the move cards) wrote the shortest *delta*
explanation sufficient for the same reader holding the card. Then three Haiku instances
reconstructed the full argument: from A's text; from B's text with the card; from B's text
without the card. A Sonnet graded all 69 reconstructions blind, in shuffled order
(`experiments/e2/`).

**Result.**

| Measure | Free-standing (A) | Delta with card (B) | Delta without card |
|---|---|---|---|
| Words, 23 items | 4,665 | 4,869 | same text |
| Reconstructions graded complete and correct | 16 | 14 | 14 |
| graded right with a gap | 5 | 7 | 9 |
| graded wrong | 2 | 2 | 0 |
| Steps marked by the reconstructor as supplied from outside the text | 45 | 58 | 58 |

Length ratio B to A: geometric mean 1.05, bootstrap 95% interval 1.01 to 1.10; B was shorter
on 8 of 23 items. Paired sign tests on grades show no difference between any two conditions
(p from 0.51 to 1.00).

**Reading.** The hypothesis was that a reader who holds the move needs fewer words. It was
not confirmed: the delta explanations were slightly longer, no better reconstructed, and the
card made no measurable difference. Naming what plays each role costs about as many words as
it saves. The plan was changed accordingly (build procedure, Step 2; strategy, Invention 1).

**Limits.** This tests terse proof ideas for a strong reader, written by models and
reconstructed by a model that already knows the mathematics; such a reader gains little from
any card. It does not test a learner's recall after months, which is what the moves are for.
23 items and one writer per condition is a small experiment.

## 7. Review of the specs

**Method.** A stratified sample of 24 trunk specs (two per Book) was split among four
reviewer models. Each checked every statement, kernel and problem, solved the problems, verified
numbers by computation, classified defects (E1 false statement, E2 unsolvable or mis-placed
problem, E3 prerequisite not taught, E4 wrong proof idea, E5 imprecise wording) and fixed them
in place (`review/RV1.tsv` to `RV4.tsv`).

**Result.** 25 defects in 24 specs (1.04 per spec); 8 specs had none. Five false statements,
one missing prerequisite, one wrong proof idea, eighteen imprecisions. No unsolvable problem
was found. Examples: LU factorization claimed unique for singular matrices; ruled surfaces
said to have zero curvature (it is non-positive); the total-variation bound for random walks
on groups stated without its square.

**Reading.** The specs are good enough to build from but not error-free. Extrapolating, about
a hundred defects remain in the 103 unreviewed trunk specs, some thirty of them mathematical.
The build procedure's audit step must be run on every unit; it is not optional.

## 8. Form

`tools/validate.py` and `tools/validate_canopy.py` check every spec against its template:
required sections, 6 to 10 tagged beats, 8 to 12 tagged problems each tied to a beat,
identifiers that exist, prerequisites that precede. Result: 127 trunk specs, 0 errors;
207 canopy files (173 rungs, 34 destinations), 0 errors. Warnings (28) are word counts above
target and destination lists that differ between a rung and the skeleton.
Of 630 proof kernels, 82 exceed 30 words against a rule of 25: the rule is not yet met.

## 9. How to rerun

```
python3 tools/validate.py && python3 tools/validate_canopy.py   # form
python3 tools/checks.py                                         # coverage, removal, composition
python3 tools/prune_problems.py                                 # removal test on problems (dry run)
python3 tools/exp_e1.py 06-quality/experiments                  # rater agreement
```
