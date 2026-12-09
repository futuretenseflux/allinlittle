# A compressed path through all of AI: the plan

Plan dated **9 December 2026**. This is a plan, not the content: it specifies a path from school arithmetic to the research frontier of AI in enough detail that other models can build it, unit by unit, as a reader progresses.

## The strategy in brief

AI is usually taught as a long list of methods. This plan teaches it as **five questions** that every method answers (what it is given, the shape of its answer, what counts as good, how a good answer is found, why to believe it) and **seventeen recurring answers**, called Keys. Each Key is taught once by building something; after that, most of the field is met as recognition: an idea the reader already holds, with one thing changed. Everything is tried on the same four small worlds and one growing codebase, mathematics arrives at the moment a problem needs it, and one question, *can a machine add?*, is asked in every part and answered differently by each paradigm. What lasts is kept apart from what moves, so the path can be kept current by refreshing small dated files.

The result is a trunk of 45 units, estimated at 358 hours, half of them practice that runs on a laptop or a free cloud notebook, and 16 routes into depth in one subfield each.

## Where everything is

| You want | Read |
|---|---|
| The compression strategy, every invention, why each should work and the evidence | [`01-strategy.md`](01-strategy.md) |
| The map of AI: 1,029 items, each traced to where it is taught or why it is left out | [`02-map/README.md`](02-map/README.md), [`02-map/map.csv`](02-map/map.csv) |
| The path: order, what each unit holds, dependencies, entry points, routes into depth | [`03-path.md`](03-path.md) |
| Every unit as a spec (45 files) | [`04-units/`](04-units/), template in [`_TEMPLATE.md`](04-units/_TEMPLATE.md) |
| Depth in one subfield, up to its frontier (16 Ascents, plus how to make another) | [`05-ascents/`](05-ascents/), [`A00-make-your-own.md`](05-ascents/A00-make-your-own.md) |
| The builder's guide: procedure, conventions, voice with a sample passage | [`06-builders-guide/README.md`](06-builders-guide/README.md), [`conventions.md`](06-builders-guide/conventions.md), [`voice-and-sample.md`](06-builders-guide/voice-and-sample.md) |
| The frontier: update procedure and 37 dated, sourced cards | [`07-frontier/update-procedure.md`](07-frontier/update-procedure.md), [`07-frontier/cards/`](07-frontier/cards/), [`changes-since-mid-2025.md`](07-frontier/changes-since-mid-2025.md) |
| The quality checks and their results | [`08-quality/checks.md`](08-quality/checks.md), [`check-report.md`](08-quality/check-report.md), [`readability-test.md`](08-quality/readability-test.md) |
| Where the plan is thin | [`08-quality/weaknesses.md`](08-quality/weaknesses.md) |
| Generated tables and one builder pack per unit | [`data/`](data/) |
| The scripts that check the plan and generate the tables | [`scripts/`](scripts/) |
| Raw evidence: research, inventories, laptop experiments, the fit test, the pilot build | [`evidence/`](evidence/) |

Read `01-strategy.md` and `03-path.md` first. Then one spec to see the grain: [`04-units/U03.md`](04-units/U03.md) (early) or [`04-units/U24.md`](04-units/U24.md) (middle).

## The path at a glance

| Book | Title | Units | Hours |
|---|---|---|---|
| 0 | Prologue: the whole in a nutshell | P0 | 3 |
| I | Numbers that learn | U01–U09 | 79 |
| II | Thinking by search and rule | U10–U14 | 38 |
| III | Learning from data | U15–U19 | 35 |
| IV | Deep learning | U20–U27 | 67 |
| V | Making | U28–U30 | 24 |
| VI | Acting | U31–U36 | 44 |
| VII | The present: foundation models and agents | U37–U44 | 68 |
| | **Trunk** | **45** | **358** |
| | One Ascent (of 16) | | 80–120 |

Readers who already know more enter later: every unit ends with an exit check, and five gates bundle those checks into recommended starting points (`03-path.md`, "Entry points").

## What was tested

Full results are in `08-quality/checks.md`. In one line each:

- **The Five Questions** were tested on a random sample of 60 standard methods and 100 recent papers by two independent annotators. They fit about four methods in five, fit non-method work unevenly, and were revised twice because of what failed.
- **Coverage** was audited against an inventory compiled independently from textbooks and venue subject areas. The audit found 18 gaps, all since fixed; every item rated as common knowledge is in the trunk.
- **Seventeen keystone experiments** were written and timed on one core of a weak machine with no GPU. All fit the laptop budget and show their lesson, some only after tuning.
- **One unit was built** from its spec alone, then read cold by a fresh model and by an expert model. Both failed the draft, which is what the test is for; the builder's guide and the spec were corrected from what they found.
- **Mechanical checks** (order, prerequisites, recurrence of Keys, seeds, cards, ledger, removal tests) pass, and can be rerun: `python3 scripts/check.py`.

## What is not established

No person has read any of it. The hours are estimates, least safe for a reader starting from arithmetic. One pilot unit was built and not revised to a pass. The Ascents are specified and untested. Exercises that need a language model have not been run. `08-quality/weaknesses.md` gives all seventeen points.

## Decisions for the owner

1. **Seventeen Keys or fifteen.** Three Keys passed the recurrence rule only after recognition scenes were added. Keep all, or demote K-CACHE and K-SCALE to themes (`weaknesses.md`, point 8).
2. **Voice.** The plan reads "like a classic novel" as continuity and preparation, with no invented characters (`voice-and-sample.md`). Confirm, or ask for characters; only that file changes.
3. **Edit the specs first, or fix as you build.** The specs are uneven and longer than intended. An editorial pass by one model over all 45 would cost roughly what drafting did; the alternative is to let each build correct its own spec, as the pilot did.
4. **Where to start building.** The plan recommends P0 to U03 for one real reader, logging time and stuck points, before anything else is built. That is the cheapest way to test the two largest risks: the hour estimates and the readability of Book I.

## Using the plan

To build a unit, give a builder model: the unit's spec, the three files in `06-builders-guide/`, `08-quality/readability-test.md`, and the unit's pack from `data/packs/`. The procedure is in the builder's guide. To refresh the frontier, follow `07-frontier/update-procedure.md`; every card states its own review date. After any change to specs, Ascents or the map, rerun the scripts:

```
python3 scripts/make_cards.py          # rebuilds every card from evidence/research and overwrites it; do not run once cards have been refreshed by hand
python3 scripts/check.py               # checks; regenerates data/ and 08-quality/check-report.md
python3 scripts/make_builder_pack.py --all
```
