# The compression strategy

This document says what is being optimized, where the hours go in the usual route, the eight
inventions that remove them, the alternatives rejected, and what "optimal" is allowed to mean.
Results of every test named here are in `06-quality/checks.md`. Weak points are in
`06-quality/weaknesses.md`.

## 1. What is optimized

**Objective.** Minimize the reader's hours from school arithmetic to the finish line.

**Finish line.** (a) Every item of the external map (`02-map/`) known at its stated level:
L3 reconstruct, L2 use, L1 recognize. The map was compiled from published qualifying-exam and
first-year graduate syllabi in 17 areas, so "known at level" approximates "could sit the
examination". (b) For any one of 34 research fields, a ladder to the point of reading current
papers and starting a small investigation.

**Constraints.** These are not traded against hours.
1. *First-meeting readability.* Every idea is fully explained to someone who has never seen it.
2. *Working knowledge.* Every technique is exercised by a problem the reader actually does.
3. *Buildability.* Each unit can be written from its own spec by a model that sees nothing else.
4. *Truth.* Nothing false is taught as a stepping stone and later retracted.

**Trade-offs made, so you can challenge them.**

| Choice | In favor | Cost accepted |
|---|---|---|
| Breadth of the trunk over examination polish | the finish line asks for all core fields | exam speed needs extra practice (the optional gauntlets) |
| Rigor the first time, no informal first pass | removes whole repeated courses | a steeper Book 4; more care needed from builders |
| A single recommended order over a free graph | a novel needs one line; readers prefer a route | some readers could go faster on a personal route (the graph is provided) |
| Levels L1 and L2 for much of Books 8 to 12 | time goes where examinations and later units need it | the reader is not exam-ready in every sub-topic of every field |
| Statistics, numerics, computer science inside the trunk at compressed depth | a research mathematician's working breadth | below a specialist qualifying standard in those areas |
| Frontier units built live, not specified now | the frontier moves; a fixed text would be stale | quality depends on the builder's literature search at build time |
| Problems chosen to be few and load-bearing | reader time is the scarce resource | fluency must be topped up by scales, and retention relies on built-in returns |

## 2. Where the hours go in the usual route

The conventional route was not designed; it accreted. Four kinds of waste follow.

1. **Repetition across levels.** The same idea is taught informally, then rigorously, then
   generally: calculus, then analysis, then measure theory; matrices, then vector spaces, then
   modules and operators; school probability, then calculus-based, then measure-theoretic.
2. **Repetition across fields.** The same construction is taught as new each time under a new
   name: the quotient appears as fractions, modular arithmetic, quotient groups, rings, spaces,
   $L^p$, homology; "extend from simple objects by continuity" appears in the Riemann integral,
   the Lebesgue integral, the Fourier transform on $L^2$ and the Ito integral.
3. **Content with no later use.** Much school and some university material is taught by
   tradition and never used again.
4. **Unspaced, undirected practice.** Long homogeneous problem sets right after a topic, which
   the evidence says is the least efficient use of practice time
   (`evidence/learning-science.md`, sections 2 and 9).

The strategy attacks each: (1) by teaching once in a form that never needs unlearning; (2) by
naming the recurring constructions and teaching later instances as differences; (3) by pruning
against an external map with a removal test; (4) by a small tagged problem set with returns
built in.

## 3. The eight inventions

Each entry gives: what it is, why it should work, how it is tested, and its limits. None of the
underlying ideas is wholly new; `evidence/prior-art.md` records the debts. What is new is
their combination into one checked design, and the machinery that makes each one testable.

### Invention 1. The Move Ledger and delta teaching
- **What.** Twenty-four named moves (`moves.md`): GLUE, COMPLETE, LINEARIZE, DUALIZE and so on.
  Each is taught once, in full, from at least two concrete cases compared side by side, then
  named. Every later occurrence is tagged in the unit's spec, and the builder writes only the
  delta: what is new this time. Every beat of every unit is classified as `NEW`, `MOVE`,
  `TRANSFER` or `RETURN`, so the plan knows how much of mathematics is genuinely new ideas and
  how much is known moves applied to new objects.
- **Why it should work.** Learning an abstract schema from several analogous cases and then
  being cued to reuse it is one of the better-supported findings on transfer; spontaneous
  noticing is rare, so the text must name the move each time (learning-science, section 1).
  Mathematicians report exactly this compression from the inside (Thurston, prior-art B5).
- **Tests and results.** (a) *Reproducibility*: three models independently tagged 238 map
  concepts as new idea, move instance or transfer. They agreed on the type for 70% (Fleiss
  kappa 0.47), and where all three said "move" they named the same move 60% of the time:
  moderate agreement. (b) *Delta-encoding*: 23 results were explained twice, free-standing and
  as a delta for a reader holding the move card. **The delta versions were not shorter**
  (ratio 1.05). The saving in exposition that this invention was expected to give did not
  appear, and the build procedure no longer budgets for it. (c) *Recurrence*: every move is
  used in at least 11 trunk units and 5 Books; none was cut. (d) *Composition*: 39% of the
  trunk's 1,135 beats are tagged `NEW`; in Books 5 to 11 about a third.
- **What the invention is now claimed to do.** Not shorter text, but one vocabulary across 300
  units: a reader meets "glue, then check it is well defined" twenty-four times under one name
  and is asked each time what plays which role. Whether that improves recall and the ability
  to start a proof is the untested claim.
- **Limits.** No experiment has tested named moves over months of study. Far transfer often
  fails in the literature. The test subjects available here are language models, which already
  know the mathematics, so tests (a) and (b) measure the *code*, not human learning.

### Invention 2. The Cast
- **What.** Thirty-two mathematical objects (`cast.md`) that recur as the standing examples:
  the circle, the torus, $\mathbb{Z}/n$, the Gaussian integers, the random walk, the vibrating
  string. Each has an arc: what the reader learns about it, unit by unit.
- **Why.** A new idea is cheapest to absorb on a familiar object; each return is also a spaced
  retrieval of everything known about that object. It is what makes the book a novel: the
  characters are the mathematics.
- **Tests.** The validator counts units and Books per cast member, and cuts or merges any that
  fail to recur.
- **Limits.** A fixed cast can make examples feel narrow. Builders may bring in an outside
  example when no cast member fits, and must say so.

### Invention 3. Rosetta transfers
- **What.** Fourteen dictionaries between theories with the same skeleton (`rosetta.md`):
  integers and polynomials; Galois theory and covering spaces; measure and probability; number
  fields and curves. One side is taught in full, the other by reading the dictionary, with the
  breaks in the dictionary marked as the place where the second theory has content of its own.
- **Why.** Whole courses are, to a first approximation, translations of other courses. Weil's
  observation (prior-art B7) is that such dictionaries are most useful while the two sides stay
  distinct and their mismatches are recorded.
- **Tests.** Beats tagged `TRANSFER` are counted; the delta-encoding test includes transfer cases.
- **Limits.** A dictionary can hide real differences. Every stone therefore has a "where it
  breaks" column that builders must teach.

### Invention 4. Keystones and the Kernel Ledger
- **What.** Thirteen theorems are proved again and again with the tools of different Books
  (`keystones.md`): the fundamental theorem of algebra five times, $\sum 1/n^2$ six. And every
  theorem at L3 is stored as a *kernel*: one sentence of at most 25 words from which the proof
  can be regrown. Later problems ask the reader to regrow proofs from kernels.
- **Why.** Re-proving a known statement is retrieval practice at expanding intervals, the
  strongest of the practice effects (learning-science, section 2), obtained without adding
  content. Kernels are what experts actually retain.
- **Tests.** The validator checks each keystone's returns exist; `tools/ledger.py` extracts all
  kernels and checks the length rule.
- **Limits.** Whether a 25-word kernel suffices for a learner to regrow a proof months later is
  untested; the "connect" problems are the mechanism that would reveal failure.

### Invention 5. One pass, in forms that never need unlearning
- **What.** Each subject is taught once, at the first point where it is natural, in the form
  that survives to research level. The derivative is the best linear approximation from its
  first day, in any dimension. Limits live in metric spaces from the start. The integral is
  built by extending from step functions, so the Lebesgue integral is the same move again.
  Linear algebra precedes calculus. `conventions.md` section 4 lists 24 such definitions.
  Subjects that the usual route teaches apart are fused where one explains the other:
  measure theory with probability (Book 6); complex analysis with the fundamental group and
  covering spaces (Book 7); functional analysis with the differential equations that created
  it (Book 9); number rings with algebraic curves (Book 10). Numerical methods are taught as
  the computational shadow of each theory, then gathered.
- **Why.** It removes repetition across levels outright. The usual argument for an informal
  first pass is that abstraction without examples fails (New Math, Bourbaki: prior-art D1, B1).
  The answer here is concreteness without falsehood: the first instance is concrete and
  familiar, but the definition given is already the general one.
- **Tests.** The canon crosswalk (`02-map/canon/`) shows which of 550 chapters of 40 standard
  textbooks are kept, merged, demoted or cut (`02-map/map.md`, section 3). The cold-reader test on pilot units checks
  whether the one-pass form is readable at first meeting.
- **Limits.** This is the riskiest invention for real readers. Evidence on concrete-first
  versus abstract-first is contested (learning-science, section 5). Book 4 in particular asks
  a great deal. If readers stall there, the remedy is more worked examples inside the same
  definitions, not a return to two passes.

### Invention 6. Pruning against an external map, with a removal test
- **What.** The denominator is not ours: 4,157 items from qualifying syllabi in 17 areas, and
  the Mathematics Subject Classification for breadth. Every item is traced to the unit that
  teaches it or is excluded with a reason. Every unit states what would be lost if it were cut,
  and a script checks the claim: which map items have no other home, which later units depend
  on it. Units and problems that lose nothing are cut. Depth is rationed by level: L3 where
  examinations and later units need it, L1 where recognition is enough.
- **Why.** "Weigh study time against knowledge gained" needs an independent measure of
  knowledge. Syllabi are imperfect but external, public and challengeable.
- **Tests.** Coverage and removal reports; a held-out test on real past examination problems
  from universities, sampled before looking at the specs.
- **Limits.** Syllabi reflect tradition, including its omissions. The helpers could fetch only
  summaries of many syllabus pages, and item frequencies are their estimates.

### Invention 7. Load-bearing problems
- **What.** Four kinds of practice (`conventions.md` section 7). *Problems* are few, hand-picked
  and tagged with the techniques they exercise; each either creates the need for an idea,
  builds a piece of the theory the text then uses, applies it, reaches back to an earlier unit,
  or probes where a theorem fails. *Scales* are generated drills for the handful of skills that
  must be automatic, repeated until a gate is passed and then stopped. *Gates* let a reader
  skip a unit. *Gauntlets* are optional examination practice.
- **Why.** Understanding and fluency need different practice. Mixing and spacing beat volume
  (learning-science, sections 2 and 9); attempting a problem before instruction helps when
  consolidation follows (section 4); defining the minimum as problems one can solve is
  Arnold's idea (prior-art A7).
- **Tests.** A set-cover analysis over problem tags: every technique item of the map is
  exercised; a problem whose every tag is covered elsewhere and which carries no story role is
  a removal candidate.
- **Limits.** No verified source says how much practice fluency needs (section 9). "Smallest
  set" is therefore defensible for experience of each technique, not for speed under
  examination conditions. The gauntlets exist because of this.

### Invention 8. A plan that machines can build and check
- **What.** Every unit is a spec with machine-readable front matter. Scripts in `tools/`
  validate specs, compute what the reader knows on arriving at any unit, trace coverage, run
  the removal test, and print the shortest route to any destination. Eleven reusable
  *instruments* replace one-off simulations. The canopy shares rungs between fields. The
  frontier is not written down but generated at reading time by a protocol.
- **Why.** Consistency across 300 separately built units cannot rest on goodwill. And a plan
  whose claims are computed can be challenged by rerunning the computation.
- **Tests.** A pilot: units built from spec alone by the intended builder models, then read
  cold by a fresh model at the stated prerequisite level, which reports where it got stuck.
- **Limits.** Scripts check form and bookkeeping. They cannot check that a spec's mathematics
  is right or its story good; that rests on review and on the pilot.

## 4. Alternatives considered and rejected

| Alternative | Why not |
|---|---|
| The spiral (informal, then rigorous, then general) | It is the source of repetition across levels. Its real virtue, concreteness, is kept by Invention 5. |
| Abstraction first: categories, then everything as an example | Maximal on paper, but history says it fails learners (prior-art B1, D1, D2). Here category language arrives in T05.13, after the reader owns a dozen examples of each notion. |
| Historical order | Motivating, and used freely inside units; but history took detours that a reader need not repeat. |
| Problems only (Moore method) | Strong on ownership, weak on coverage per hour (prior-art D3). Its core is kept in the "forge" problems. |
| A compressed survey field by field | Exists already (prior-art A1, A2); keeps the repetition across fields, and usually drops the problems. |
| A prerequisite graph with no recommended line | Readers are reported to prefer a route (prior-art C5), and a novel needs an order. The graph is provided behind the route. |
| Acceleration by difficulty | Selects survivors; it does not teach (prior-art D4). |

## 5. What "optimal" means here

No proof of global optimality is possible, and none is claimed. What is claimed, and checked,
is a *local* optimum of a stated objective:

- **Coverage:** every map item is traced or excluded with a reason.
- **Minimality:** no unit and no problem can be removed without losing something named.
- **Order:** every prerequisite precedes its use; the route is one of many valid orders, chosen
  for narrative continuity.
- **Criteria:** stated in section 1, with the trade-offs.
- **Readability:** tested on pilot units by cold readers.

What is *not* checked, because it cannot be without human readers: that the planned hours are
right; that the moves transfer over months; that the one-pass order is the fastest for a given
person. `06-quality/weaknesses.md` says more, and proposes how to find out.

## 6. Planned hours

Planned reader-hours for the trunk, by Book, are printed by `python3 tools/skeleton.py`:
1,642 in total (the first design had 1,528; writers' reports and the coverage audit added the
rest). These are planning figures, not measurements. For comparison, and under the
usual credit-hour convention (one class hour plus two of study per week), school mathematics
after arithmetic, a mathematics degree and the first graduate year with preparation for three
or four qualifying examinations come to something like 4,500 to 6,000 hours, and reach three
or four fields, not sixteen. So the plan aims at a threefold to fivefold saving in time
together with a several-fold gain in breadth. Whether real readers achieve it is the largest
open question in the plan.

## 7. Evidence at a glance

| Invention | What was tested | Result | Where |
|---|---|---|---|
| 1 Move Ledger | rater agreement; length of delta explanations; recurrence | moderate agreement; no saving in length; all 24 moves recur widely | `06-quality/checks.md` sections 5 and 6 |
| 2 Cast | recurrence per character | 30 of 32 characters appear in 3 or more Books; the Gaussian integers and the three-sphere in only 2 (5 units each), kept because ladders use them | structure report, section F |
| 3 Rosetta stones | beats taught by dictionary | 54 beats in the trunk | structure report, section E |
| 4 Keystones and kernels | returns exist; kernel length | 13 keystones return as planned; 630 kernels, 82 longer than 30 words | `03-path/kernel-ledger.md` |
| 5 One pass | crosswalk; pilot unit T04.04 | 31% of textbook chapters merged; the pilot unit was mathematically sound but did not pass the cold-reader mark | `02-map/map.md`; checks section 4 |
| 6 Pruning against a map | coverage; removal; held-out examination problems | all items traced; one unit and 32 problems fail removal; 82% of 235 real problems fully covered | checks sections 1 to 3 |
| 7 Load-bearing problems | technique cover; removal | all but one claimed technique exercised; 1,378 problems kept | checks section 2 |
| 8 Machine-buildable plan | validators; three pilot builds | 0 format errors in 334 files; pilots exposed 18 gaps in specs and guide: 11 fixed by rule or tool, 6 left for the specs' next revision, 1 not a defect | checks section 4; `06-quality/spec-issues.md` |
