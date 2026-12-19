# A compressed path through reinforcement learning

**All Reinforcement Learning in Little** is one space in six Books. These are instructions for building it. The [outline](../outline.json) puts the 24 units on the shelf. The first chapter, [Learning from consequences](../content/R01/), is available as a pilot. Its [sampling experiment](../bench/samples.py) runs with the Python standard library.

Start with school arithmetic and a record of ten decisions. Finish by reconstructing a recent paper’s central claim and designing an experiment that can distinguish it from a rival explanation. The central question is what a system can learn about an action from the consequences it actually observes. Every time an assumption about those observations fails, the next technique has a job to do.

| Book | Question | Units | Hours |
|---|---|---|---:|
| 1. Decisions and consequences | how can one decision change the value of the next? | R01–R04 | 33 |
| 2. Learning what cannot be enumerated | what can we learn about states we have never visited? | R05–R08 | 49 |
| 3. Learning to act | how do we improve a policy from samples? | R09–R12 | 48 |
| 4. Language, preference and reasoning | what can a model learn from the answers it generates? | R13–R16 | 50 |
| 5. Intelligence in an environment | what changes when information is incomplete and other agents act? | R17–R20 | 57 |
| 6. Scale, guarantees and discovery | how do we tell whether an improvement is real? | R21–R24 | 48 |

Budget **285 reader-hours** for the trunk, including the main exercises. These are estimates, excluding extended projects and Ascents. The 66,000-word allocation is for the central argument. The [shared authoring rules](../../../AUTHORING.md) set the final page budget, including worked cases and recovery after problems. Test both estimates before commissioning whole Books.

## Where everything is

| Need | File |
|---|---|
| What to explain once, what to revisit | [Strategy](01-strategy.md) |
| The 163 subjects and six reading groups | [Map](02-map/README.md) · [CSV](02-map/map.csv) · [Reading assignments](02-map/references.md) |
| Order, prerequisites, late entry and overlap with AI | [Path](03-path.md) |
| A specification per unit, including the 65 numbered projects | [Units](04-units/) · [first decision](04-units/R01.md) · [reasoning RL](04-units/R15.md) |
| Six optional research routes | [Ascents](05-ascents/README.md) |
| How to write one unit without reading the other 23 | [Builder’s guide](06-builders-guide/README.md) · [Conventions](06-builders-guide/conventions.md) · [Voice](06-builders-guide/voice.md) |
| Which claims expire | [Frontier update procedure](07-frontier/update-procedure.md) · [Research briefs](07-frontier/cards/) |
| How to audit the work | [Checks](08-quality/checks.md) · [Weaknesses](08-quality/weaknesses.md) |

From this directory run `python3 scripts/check.py`. To assemble a self-contained planning packet for a model, run `python3 scripts/check.py R15 > /tmp/R15.md`. Replace R15 with any unit ID. Supply the predecessor’s actual closing page and verified sources when drafting.

**Scope of the checks.** The inventory traces the proposed curriculum. It is not an independent survey of the field. Structural checks do not establish that every named method can be learned in the space allotted. R01 has an executable pilot. Human readability, retention and the later units remain untested.
