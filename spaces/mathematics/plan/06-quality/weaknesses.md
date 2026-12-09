# Honest weaknesses

What this plan does not establish, where it is thin, and what would find out. Ordered by how
much each could matter. Results referred to here are in `checks.md`.

## 1. No human has read any of it

Every test in this plan used language models as writers, raters, readers and judges. Models
already know the mathematics. They can check that a text is self-contained, that a proof is
correct, that a problem is solvable and that a syllabus item is taught. They cannot tell us
whether a person would learn from it, how long it would take, or what they would remember a
year later. The three claims that matter most are therefore untested:

- **The hours.** 1,642 planned hours for the trunk are planning figures. The unit writers
  judged the first allocation too tight and it was raised on 36 units; nobody has measured one.
  The claimed saving over the usual route (threefold to fivefold) is an estimate built on an
  estimate.
- **One pass is enough.** Teaching limits in metric spaces and the derivative as a linear map
  at first meeting is the riskiest design choice. The research on concrete-first against
  abstract-first teaching is contested (`01-strategy/evidence/learning-science.md`, section 5).
- **Moves transfer.** No study has followed learners using a named vocabulary of proof moves
  over months. Far transfer often fails in the literature.

**What would find out:** three to five human readers at entry point E1 or E2, each reading the
same six consecutive units with time logged and gates taken, then a retention check after a
month. Book 4 is the place to test first.

## 2. The one experiment on the central invention did not confirm the saving in length

Experiment E2 compared a free-standing explanation of 23 results with a "delta" explanation
written for a reader who holds the move card. The delta explanations were **not shorter**
(about 5% longer). So the Move Ledger does not make exposition shorter, at least at the level
of a proof idea for a strong reader. The plan no longer assumes it does: the build procedure
budgets words by level, not by tag. What the moves may still buy is recall and the ability to
start a proof, which E2 does not measure. The time saving of the plan rests on the other
inventions: one pass (5), pruning by level (6) and few problems (7).

## 3. Agreement on what counts as "a known move" is only moderate

Three models classified 238 map concepts as new idea, known move, or dictionary transfer.
They agreed on the three-way type for 70% of items (Fleiss kappa 0.47) and, when all three
said "move", named the same move 60% of the time. That is real structure, not noise, but the
24 moves are not sharp categories: the share of mathematics that is "known moves on new
objects" (the raters said 71% to 80%; the unit specs tag 62% of beats as not new) depends on
who is counting.

## 4. Depth is uneven by design, and thin in four places

The trunk aims at the working breadth of a research mathematician. Against real past
qualifying-examination problems (235 sampled before reading the specs) the trunk covered 82%
fully, with wide variation:

- **Logic is below specialist qualifying standard.** 5 of 15 problems from logic qualifying
  examinations were covered (7 of 15 after repairs to T12.02 and T12.04). Priority
  arguments, forcing axioms, the fine structure of L and models of arithmetic are ladder
  material (D-LO), and some of it (Tennenbaum's theorem, recursive inseparability) is taught
  nowhere.
- **Statistics**: 52% of the statistics map is taught in the trunk at level; the rest sits in
  the D-ST ladder. A reader of the trunk could not sit a statistics qualifying examination.
- **Algebraic geometry beyond curves** is at L2 in the trunk (T10.12); schemes and cohomology
  are in shared rungs S01 to S05.
- **Stochastic calculus** in the trunk stops at Ito's formula for diffusions; general
  semimartingales are in rung S27. Two of 30 probability problems needed them.

Smaller holes found by the held-out test and not yet repaired: reverse-mode automatic
differentiation (taught nowhere), Hamilton-Jacobi weak solutions beyond L2, similarity
solutions of nonlinear diffusion, stability regions of multistep methods, matroid polytopes.

## 5. The specs contain errors

Four reviewers checked 24 of the 127 trunk specs: 25 defects, about one per spec; 7 of them
mathematical or structural (a false uniqueness claim, a wrong sign, a wrong proof idea), 18 of
wording or precision. All 25 were fixed, and a wrong sign found by chance in a 25th spec. The
other 103 trunk specs and all 173 rung specs have had no such review, so by the same rate
roughly a hundred defects remain in the trunk specs, of which perhaps thirty are mathematical.
The build procedure's audit step (a second model checks every statement and solves every
problem) is the planned defense. The rung specs were written faster and from memory of the
literature; expect a higher rate there.

## 6. The pilot units did not pass the plan's own readability mark

Three units were built from their specs alone. Mathematical audits found no serious errors.
But none passed the cold-reader mark. The readers logged 1.8, 2.9 and 1.5 stuck points per
1,000 words against a limit of 2 with no undefined term and no false statement; two units
each contained one false statement that the audit had missed (a missing hypothesis; a wrong
"only if"). Part of the failure was the test's fault (the gate questions were counted; the
reader was given a shortened state) and part was the guide's (the label "Kernel:" collided
with the kernel of a linear map; scales were left out of the unit). Those were fixed in the
guide. The units themselves were not rebuilt and retested, so there is no evidence yet that a
unit built by the revised procedure passes. One unit also ran a fifth over the length target.

## 7. The map is second-hand

- The syllabus items were compiled by helper models from web pages they could often read only
  as summaries. Frequencies are estimates. Technique and problem-type items were partly
  inferred from topic lists.
- The textbook crosswalk was written from memory of the books.
- The MSC table lacks about ten three-character classes and its titles are paraphrased.
- Syllabi encode tradition. Whatever tradition omits (much of modern applied mathematics,
  data science, mathematical biology) the map omits too.

## 8. The canopy is a first design

- 173 rung specs were written in one pass with economy in mind; sources are often cited from
  memory and marked so. None was reviewed.
- Frontier landmarks in the 34 destination files are dated December 2026. Where a helper
  could check a paper on arXiv it did; items marked `[from memory]` or `[unverified]` must be
  checked at build time. The frontier protocol requires a live search for exactly this reason.
- Rung writers reported dozens of places where a rung needs something the trunk does not
  teach (Coxeter groups, Hardy's inequality, Fraisse limits and so on). Each rung teaches the
  missing piece inside itself, so ladder hours (92 to 318 before the frontier units) are
  probably underestimates.
- Whether two frontier units can bring a reader to "begin their own research" depends on the
  quality of the live literature search and on the reader. The plan provides a procedure, not
  a guarantee.

## 9. Problems: "smallest sufficient set" is argued, not shown

- Every technique in the map is tagged to a problem where possible, and the removal test cut
  32 problems. But tags were assigned by the same writers who wrote the problems.
- No verified source says how much practice fluency needs. The scales (drills to a gate) and
  the optional gauntlets are the hedge.
- 7% of problem tags point at a technique whose home unit is not among the unit's
  prerequisites; on a single-field route such a problem may assume a unit the reader skipped.

## 10. Learning-science support is selective

`evidence/learning-science.md` verifies 30 references by DOI lookup, but several effect sizes
and details are from memory and marked so. The evidence supports the general mechanisms
(retrieval, spacing, comparison of cases, worked examples). It does not show that this
particular combination works for mathematics at this level; nothing does.

## 11. Things a script cannot check

The validators check form: required sections, identifiers, prerequisites before use, coverage
bookkeeping. They cannot check that a narrative arc is good, that a hook is alive, or that a
unit will read "like a novel". The style guide and its sample passage set the standard; the
audit of the two pilot units rated them 4 out of 5 against it, and that is one model's opinion
of another's prose.
