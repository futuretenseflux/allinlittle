# A compressed path through all of mathematics: the plan

This folder is a complete plan for a course that takes a reader from school arithmetic to the
working breadth of a research mathematician, and then up a ladder into any one of 34 research
fields. It is a plan, not the course: every unit is a specification that a model (Claude Opus
or Sonnet) can turn into finished text without seeing the rest. Start here; everything else
is linked below.

## The plan in one page

**Shape.** A *trunk* of 127 units in 12 Books (1,642 planned reader-hours) reaches
qualifying-examination breadth in all core fields. A *canopy* of 173 rungs (36 shared between
fields, 137 belonging to one field) leads to 34 *destinations*, one per research field. Each
destination ends in two units that are written at reading time from a live literature
search: a map of the current frontier, and an apprenticeship on one recent paper.

**Strategy.** Four kinds of waste are removed from the usual route.

1. *Repetition across levels* (calculus, then analysis, then measure theory): each subject is
   taught once, at first meeting, in a form that never needs unlearning.
2. *Repetition across fields* (the quotient, taught as new seven times): 24 named *moves*,
   32 recurring objects (the *cast*) and 14 dictionaries between fields (*Rosetta stones*) let
   later units teach only what is different.
3. *Content with no later use*: every item of an external map of 4,157 syllabus items is
   traced to a unit or excluded with a reason, and depth is rationed by three levels.
4. *Undirected practice*: about eleven problems per unit, each with a stated job in the story
   and tagged with the techniques it exercises; drills only for the few skills that must be
   automatic.

The inventions, with the reasoning and the evidence for each: [`01-strategy/strategy.md`](01-strategy/strategy.md).

**What the tests found** (details in [`06-quality/checks.md`](06-quality/checks.md)):

| Question | Result |
|---|---|
| Is every map item accounted for? | Yes: 86.2% taught in the trunk at level, 5.3% one level lower, 5.2% in ladders, 3.2% excluded with reasons. Of items the map sets at the top level, 96% are taught at that level. |
| Could a trunk reader attempt real qualifying problems? | Of 235 problems sampled from published past papers before the specs were read: 82% fully covered, 13% partly, 5% not. Strong in algebra, analysis, topology, number theory; weak in logic. |
| Can a unit be built from its spec alone? | Three pilot units were built. Audits found no serious mathematical error, but cold readers found two false statements and none of the three passed the plan's own mark; the builder's guide was revised from what went wrong, and the units have not been rebuilt. |
| Do named moves shorten explanations? | No. A direct test found no saving in length. The plan no longer assumes one. |
| Are the specs correct? | A review of 24 found about one defect per spec, a quarter of them mathematical. All found were fixed; the rest are unreviewed. |
| Has a human read any of it? | No. Hours, readability for people and long-term retention are untested. |

The weak points, in order of importance: [`06-quality/weaknesses.md`](06-quality/weaknesses.md).

## Decisions for you

1. **Test on people before building in bulk?** I recommend building Book 1 and the first six
   units of Book 4, and giving them to three to five readers with time logged. Book 4 is
   where the one-pass design is most likely to fail.
2. **Depth in statistics, logic and algebraic geometry.** The trunk gives these the breadth a
   working mathematician carries; specialist depth is in the ladders. If you want
   qualifying-examination depth in any of them inside the trunk, say which; my estimate is 40
   to 60 more hours each.
3. **The closing unit T12.05** (8 hours) teaches no map item and nothing depends on it. I kept
   it as the place where the moves are gathered and a destination is chosen. Cut it if you
   want strict minimality.
4. **The eleven instruments** (interactive tools such as the Plane Mapper) are specified but
   not built. They are software, built once and reused by 174 presets. Decide whether to
   build them or have units fall back on static figures.
5. **Which model builds what.** In the pilot, Sonnet built two early units in which the audit
   found only minor errors and the cold reader one false statement. I suggest Sonnet for Books 1 to 4 and Opus from Book 5 on and for all
   rungs, with a different model as auditor each time.

## Where everything is

| You asked for | File or folder |
|---|---|
| 1. The compression strategy and every invention | [`01-strategy/strategy.md`](01-strategy/strategy.md); the moves [`moves.md`](01-strategy/moves.md), cast [`cast.md`](01-strategy/cast.md), dictionaries [`rosetta.md`](01-strategy/rosetta.md), keystone theorems [`keystones.md`](01-strategy/keystones.md); evidence in [`01-strategy/evidence/`](01-strategy/evidence/) |
| 2. The map: kept, merged, cut; coverage and removal results | [`02-map/map.md`](02-map/map.md); the items [`items.tsv`](02-map/items.tsv); status of every item [`coverage.tsv`](02-map/coverage.tsv); reasons [`dispositions.tsv`](02-map/dispositions.tsv); subject-classification check [`msc-summary.md`](02-map/msc-summary.md); textbook crosswalk [`canon/`](02-map/canon/) |
| 3. The path: order, dependencies, entry points, core to frontier | [`03-path/path.md`](03-path/path.md); entry points [`entry-points.md`](03-path/entry-points.md); unit lists [`trunk-skeleton.md`](03-path/trunk-skeleton.md), [`canopy-skeleton.md`](03-path/canopy-skeleton.md); every proof idea in one line [`kernel-ledger.md`](03-path/kernel-ledger.md) |
| 4. Every unit as a spec | Trunk: [`04-units/trunk/`](04-units/trunk/) (127). Rungs: [`04-units/rungs/`](04-units/rungs/) (173). Destinations: [`04-units/destinations/`](04-units/destinations/) (34). Bridges for late entry: [`04-units/bridges/`](04-units/bridges/). Instruments: [`04-units/instruments/`](04-units/instruments/). The same specs gathered by Book for reading: [`04-units/compendia/`](04-units/compendia/) |
| 5. The builder's guide | Procedure [`build-procedure.md`](05-builders-guide/build-procedure.md); style guide with sample passage [`style-guide.md`](05-builders-guide/style-guide.md); shared conventions [`conventions.md`](05-builders-guide/conventions.md); templates [`spec-template.md`](05-builders-guide/spec-template.md), [`rung-and-destination-templates.md`](05-builders-guide/rung-and-destination-templates.md); frontier units [`frontier-protocol.md`](05-builders-guide/frontier-protocol.md) |
| 6. Quality checks and honest weaknesses | [`06-quality/checks.md`](06-quality/checks.md), [`weaknesses.md`](06-quality/weaknesses.md); computed report [`reports/structure-report.md`](06-quality/reports/structure-report.md); experiments [`experiments/`](06-quality/experiments/); pilot units [`pilot/`](06-quality/pilot/); held-out examination test [`qual-test/`](06-quality/qual-test/); spec review logs [`review/`](06-quality/review/); the readability test [`readability-test.md`](06-quality/readability-test.md) |
| How it was made (audit trail) | [`07-working-notes/`](07-working-notes/): the briefs given to helper models and what each reported back |
| Optional examination practice | [`04-units/gauntlets.md`](04-units/gauntlets.md), stocked from [`04-units/reserve-problems.md`](04-units/reserve-problems.md) |

## Reading order for a first look

1. `01-strategy/strategy.md` (15 minutes): what is optimized and how.
2. `03-path/path.md`, the first two sections: the shape and the 12 Books.
3. One spec, to see what a builder receives: `04-units/trunk/T05.08-galois-theory.md`.
4. One pilot unit, to see what comes out: `06-quality/pilot/T01.07/unit.md`.
5. `06-quality/weaknesses.md`.

## How to build a unit

```
python3 tools/brief.py T05.08 > brief.md     # the spec plus exactly what the reader knows
```

Give the builder `brief.md`, `05-builders-guide/conventions.md`, `style-guide.md` and
`build-procedure.md`. Nothing else is needed. The procedure has seven steps and ends with a
cold-reader test and a mathematical audit by fresh models.

## How to check or change the plan

All scripts are plain Python 3 (PyYAML needed) and run from this folder.

| Command | What it does |
|---|---|
| `python3 tools/validate.py` | checks every trunk spec against the template |
| `python3 tools/validate_canopy.py` | checks rungs and destinations |
| `python3 tools/checks.py` | coverage, order, removal test, composition, recurrence; writes `06-quality/reports/` |
| `python3 tools/path.py D-AG` | the shortest route to a destination or unit (`--known T03.07,...` to skip what you know) |
| `python3 tools/sync.py` | reconciles skeletons, specs and strategy tables after an edit |
| `python3 tools/prune_problems.py` | the removal test on problems |
| `python3 tools/pathdoc.py`, `ledger.py`, `instruments.py`, `gauntlets.py` | regenerate the derived documents |

## Conventions of this folder

- Identifiers are stable: `T05.08` (trunk unit), `S13` (shared rung), `R-AG-02` (field rung),
  `D-AG` (destination), `T05.08-P3` (problem), `ALG-C-015` (map item).
- Levels: L3 reconstruct (prove it, solve examination problems with it), L2 use, L1 recognize.
- Dates: frontier material is as of December 2026.
- Helper models wrote most specs under written briefs; what they could not verify is marked
  `[from memory]` or `[unverified]` in place.
