# Uxx — Title

<!-- registry:start -->
(This block is generated from `data/units.yaml` by `scripts/stamp_specs.py`: Book, hours, prerequisites, Forms, Cast, Principles and the list of what the unit teaches. Do not write it by hand.)
<!-- registry:end -->

A unit spec is a compact contract between the plan and a builder who will see nothing else of the plan except the conventions and the build brief. Target length: 700–1,000 words outside the problems block. Every section below is required, in this order, with these headings.

## Purpose
Two or three sentences. The question the unit answers for the reader, and what it makes possible afterwards.

## Removal test
One or two sentences answering: if this unit were cut, what would be lost? Name the later units, Forms or abilities that would fail.

## Reader can afterwards
Four to seven bullets. Each is something observable ("derive…", "estimate…", "set up and solve…", "explain why…"), not a topic.

## Arc
Five to eight numbered beats, one or two sentences each: the order in which the story is told. Beat 1 is a concrete scene, puzzle or measurement, never a definition. The beats follow the three passes: **estimate** (get the answer roughly, by dimensions or scaling), **model** (solve one clean case completely), **machinery** (the general method). Mark where each problem sits, e.g. `[P3]`. If the unit carries a Sun beat, one beat says so.

## Must contain
Bullets naming the derivations, results and worked cases that must appear in the built unit. This is the content contract: a builder may add connective material but no major topic beyond this list and the registry's `teaches` list. New mathematics is listed here with the physical question that motivates it.

## Problems
A fenced YAML list of 5–9 problems, the smallest set that gives every technique of the unit real exercise. Exactly three carry `gate: true`. At least one is `estimate` and one is `regenerate`. No problem may ask for a result that the Arc or Must contain has the text derive first: where the text must work a standard case, the problem asks for a variant. Every tool a problem needs appears in an earlier beat or the same one. An `experiment` states the setup that makes its expected accuracy reachable.

```yaml
- id: Uxx-P1
  kind: estimate            # estimate | derive | explain | compute | experiment | data | regenerate | open
  title: Short name
  task: One or two sentences saying what is given and what is asked.
  techniques: [T01, T05]    # ids from data/framework.yaml; 1–4 per problem
  beat: 2                   # the Arc beat it sits in
  gate: false
  why: The experience only this problem gives (its own removal test).
```

## Artifacts
One line each, labelled D (diagram), S (interactive simulation), C (code listing), X (experiment with household materials) or A (analysis of real data): what it shows and why prose alone would not do. Only what genuinely helps; none is acceptable.

## Seed card
At most seven numbered lines: the few things to remember from which the rest of the unit can be rebuilt. Then one final line beginning **Drill:** naming a result the reader should regenerate from the card on a blank page.

## Rosetta lines
One line per Form listed for this unit in the registry, starting with its id and role, e.g. `F01 (use): …`. A *forge* line states the Form in general terms. A *use* line gives the dictionary: what here plays the role of what there, naming the earlier unit by title. A *seed* line says what pattern is shown without being named.

## Traps
Two to four known misconceptions or places where readers stall, each with how the text should defuse it.

## Hand-offs
What later units will assume from this one, by unit id, in one line each. Include the Sun beat if any.

## Volatile references
Register keys cited as `{{R:key}}`, each with the sentence it supports, or the single word `none`.
