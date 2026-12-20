# A compressed path through all of physics: the plan

Plan dated **20 December 2026**. This is a plan, not the content. It specifies a path from school arithmetic to the research frontier of physics in enough detail that other models can build it, one unit at a time, as a reader advances.

## The strategy in brief

Physics is long to learn mainly because the same few structures are taught again and again under different names, in courses that do not know about each other, with the mathematics taught somewhere else. This plan teaches each recurring structure once and thereafter meets it as recognition. There are **25 Forms** (the oscillator, eigenmodes, Fourier duality, the Boltzmann weight, the two-state system, the order parameter, and so on), each forged in one unit on the simplest system that shows it and then named, with a one-line dictionary, wherever it returns. **Seven physical systems** (a spring, an orbit, a string, a spin, a box of gas, a random walker, a beam of light) are carried through the whole path, so new physics arrives with only one new thing in it. Every idea is told three times at rising resolution (estimate, one solved case, general method). Mathematics is taught inside the unit that first needs it. The order follows dependency, not history: entropy by counting before thermodynamics, relativity before magnetism, two-state systems before wave mechanics, renormalisation once for magnets and again, recognised, for fields. One question, *why does the Sun shine?*, is asked in every Book and answered a layer deeper each time. Facts that will go stale are kept out of the units and cited from a dated register, so the frontier can be refreshed without rebuilding what lasts.

The result is a **trunk of 62 units, about 1,084 planned hours**, and **15 Ladders**, each taking one subfield from the trunk to its current papers.

## Where everything is

| You want | Read |
|---|---|
| The compression strategy, every invention, why each should work, the evidence | [`01-strategy.md`](01-strategy.md) |
| The map of physics: 964 independently listed topics, each traced to where it is taught | [`02-map/README.md`](02-map/README.md), [`data/map.csv`](data/map.csv) |
| The path: Books, every unit, dependencies, shortest routes, entry points, Ladders | [`03-path.md`](03-path.md) |
| Every unit as a compact spec (62 files) | [`04-units/`](04-units/), template in [`_TEMPLATE.md`](04-units/_TEMPLATE.md) |
| Depth in one subfield up to its frontier (15 Ladders, and how to make another) | [`05-ladders/`](05-ladders/), [`L00.md`](05-ladders/L00.md) |
| The builder's guide: procedure, shared conventions, voice with a sample passage | [`06-builders-guide/README.md`](06-builders-guide/README.md), [`conventions.md`](06-builders-guide/conventions.md), [`voice-and-sample.md`](06-builders-guide/voice-and-sample.md) |
| The frontier: update procedure, seven dated field snapshots, 191 sourced register entries | [`07-frontier/update_procedure.md`](07-frontier/update_procedure.md), [`snapshots/`](07-frontier/snapshots/), [`register.yaml`](07-frontier/register.yaml) |
| The quality checks and their results | [`08-quality/checks.md`](08-quality/checks.md), [`readability_test.md`](08-quality/readability_test.md), [`results/`](08-quality/results/) |
| Where the plan is thin | [`08-quality/weaknesses.md`](08-quality/weaknesses.md) |
| The plan as data: registry, vocabulary, benchmarks, coverage, one builder pack per unit | [`data/`](data/) |
| The scripts that check the plan and generate its tables and packs; the briefs given to helpers | [`scripts/`](scripts/) |

Read `01-strategy.md` and `03-path.md` first. Then one spec to see the grain: [`04-units/U05.md`](04-units/U05.md) (early) or [`04-units/U40.md`](04-units/U40.md) (middle), and one Ladder, for example [`05-ladders/L09.md`](05-ladders/L09.md).

## The path at a glance

| Book | Title | Units | Hours |
|---|---|---|---|
| 0 | First tools | U01–U06 | 108 |
| I | The linear world | U07–U09 | 60 |
| II | The principle | U10–U15 | 92 |
| III | Fields and light | U16–U22 | 124 |
| IV | Chance and heat | U23–U27 | 84 |
| V | Quantum | U28–U38 | 180 |
| VI | Quantum matter | U39–U45 | 130 |
| VII | Relativistic quanta | U46–U53 | 150 |
| VIII | Gravity and the cosmos | U54–U60 | 136 |
| IX | The edge | U61–U62 | 20 |
| | **Trunk** | **62** | **1,084** |
| | One Ladder (of 15) | 3–5 rungs and a dated top | roughly 120–200 |

A reader with one destination takes only its ancestors: the four qualifying-exam subjects need 650 hours, general relativity 326, the Standard Model 812. A reader who already knows physics enters later, through one of seven entry points defined by gate problems (`03-path.md`).

## What was tested

Full results in `08-quality/checks.md`.

- **Coverage.** An inventory of 964 topics was compiled from exam syllabi and graduate courses by helpers who could not see the plan. The first audit found 167 gaps, 48 of them serious. After repair every exam-level topic and every topic rated "any physicist should know" is in the trunk, and 118 specialist topics are in named Ladder rungs.
- **Real exam problems.** Of 72 problems from posted qualifying exams, 63 were solvable with what the plan taught and 9 lacked a specific tool; those tools were added.
- **The Forms.** On 160 random topics, two independent annotators agreed that Forms carry 71% at least in part and replace 22% outright. The strategy's claim was scaled back to match.
- **The specs.** All 62 were audited as a builder would read them and reviewed by an expert for physics: 4 blocking dependency faults, 430 ambiguities and 25 physics errors were found, and every spec was revised. A fresh re-audit of eight revised specs found about as many new ambiguities as the first audit had: the specs are good drafts, not finished contracts.
- **The pipeline.** Two half-units were built from their packs alone, read cold by a smaller model, checked by an expert model, revised and read again. Both still fail, which is what the test is for; the specs, the builder's guide and the test were corrected from what the builders and readers reported.
- **Mechanical checks** (order, prerequisites, Form recurrence and ancestry, technique coverage, register keys, Ladder contents) pass and can be rerun: `python3 scripts/validate.py`.

## What is not established

No person has read any of it. The hours are estimates, least safe for a reader starting from arithmetic. The pilot units were not revised to a pass. The Ladders are specified and untested. The research pass on the frontier ran out of search budget in every field and left 16 register entries unverified. `08-quality/weaknesses.md` gives all 24 points.

## Decisions for the owner

1. **Metric signature.** The plan uses (−,+,+,+) throughout, matching general relativity and some field-theory texts, against the (+,−,−,−) of most particle-physics papers (one conversion drill in Ladder L05). Reversing it touches `conventions.md` and about fifteen specs.
2. **One long trunk, or a short trunk plus options.** The trunk goes all the way through the Standard Model, general relativity and cosmology, because the finish line is a research physicist's breadth. The alternative is to end the trunk at the four exam subjects (650 hours) and treat Books VI–VIII as electives. The data already supports either reading; only `03-path.md` and the entry document would change.
3. **Problem density.** Specs carry the smallest set that exercises every technique twice (7.7 problems per unit), with more available on request. If the aim is examination speed by default, the "fluency reserve" should be built into every unit, at a cost of perhaps 30–50% more hours.
4. **Edit the specs first, or fix as you build.** The re-audit shows the specs still carry defects a builder will hit. Another editorial pass over all 62 would cost about what the fix round did and, on this evidence, would not converge; the alternative, which the plan recommends, is to let each build correct its own spec through its build log, as both pilots did.
5. **Where to start building.** The recommendation is U01–U03 with one real reader, logging time and stuck points, before anything else. That tests the two largest risks at the lowest cost: the hour estimates and the readability of Book 0.
6. **Voice.** "Reads like a classic novel" is taken as continuity, preparation, a recurring Cast of physical systems and a returning question, with no invented people (`voice-and-sample.md`). Confirm, or ask for something else; only that file and the packs change.

## Using the plan

To build a unit, give a builder model that unit's pack from `data/briefs/`; it contains the spec, what the reader knows on arrival, the conventions, the procedure, the voice guide and the readability test. To refresh the frontier, follow `07-frontier/update_procedure.md`. After any change to the registry, a spec, a Ladder or a snapshot:

```
python3 scripts/build_register.py    # only if a snapshot changed
python3 scripts/stamp_specs.py       # registry block of every spec
python3 scripts/build_coverage.py    # coverage map and its tables
python3 scripts/make_tables.py       # tables in 03-path.md
python3 scripts/validate.py          # all mechanical checks; writes the report
python3 scripts/make_brief.py --all  # builder packs
```
