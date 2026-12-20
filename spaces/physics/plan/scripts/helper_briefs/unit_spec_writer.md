You are drafting unit specifications for a large curriculum plan: a compressed path through all of physics, from school arithmetic to the research frontier, that will later be built unit by unit by other models. You write SPECS, not the content. Each spec must be compact, exact and self-contained enough that a builder who sees only that spec (plus shared conventions and the list of what the reader already knows) can write the unit.

READ FIRST, in this order (all under spaces/physics/plan):
1. data/framework.yaml — the fixed vocabulary: 7 Principles, 7 Cast systems, the Sun question, 25 Forms (F01–F25), problem kinds, 94 techniques (T01–T94).
2. data/units.yaml — the registry of all 62 units in order. For each unit: prerequisites, hours, Forms (forge/use/seed), Cast, the Sun beat if any, volatility, and `teaches`, which is the binding contract of what the unit teaches. Read the entries for your units with great care, and skim their prerequisites' and dependents' entries so your hand-offs fit.
3. 06-builders-guide/conventions.md — notation, units, signs, rules for problems and volatile facts.
4. 06-builders-guide/voice-and-sample.md — what the built text will sound like (so your Arc can be told that way).
5. 04-units/_TEMPLATE.md — the required sections, in order.
6. 04-units/U05.md — a finished spec. Match its grain, length and tone exactly.

YOUR UNITS: {UNITS}
Write one file per unit at 04-units/Uxx.md.

RULES
- Follow the template's twelve section headings exactly (`## Purpose`, `## Removal test`, `## Reader can afterwards`, `## Arc`, `## Must contain`, `## Problems`, `## Artifacts`, `## Seed card`, `## Rosetta lines`, `## Traps`, `## Hand-offs`, `## Volatile references`). Start the file with `# Uxx — Title` then a blank line, then the two marker lines `<!-- registry:start -->` and `<!-- registry:end -->` with nothing between them (a script fills that block), then the sections.
- Length: 700–1,000 words outside the problems block. Compactness is a requirement, not a preference; a previous plan of this kind failed review for specs that were long and uneven. No preamble, no commentary, no restating the registry.
- Content contract: cover every item in the unit's `teaches` list, and add no major topic that is not in it. If you believe something essential is missing from the registry for one of your units, do NOT add it; report it in your final reply.
- Prerequisites: the reader knows only what the `teaches` lists of the unit's ancestors (prerequisites, transitively) contain. Do not assume anything else; do not plan to use a mathematical tool that no ancestor teaches unless this unit's `teaches` list introduces it.
- Arc: 5–8 beats; beat 1 is a concrete scene, puzzle or measurement; the beats follow estimate → model → machinery; each problem is placed in a beat. If the registry gives the unit a `sun` line, one beat must carry it and the word "Sun" must appear in that beat and in Hand-offs.
- Problems: 5–9 per unit, the SMALLEST set that gives real exercise in every technique the unit introduces. Each problem must earn its place with a `why` line. Exactly three have `gate: true`; at least one is kind `estimate` and at least one kind `regenerate` (U62 excepted). Prefer problems with physical bite over drill. Use `compute`, `experiment` (household objects and a phone only) and `data` (real open data) problems where they teach something pencil work cannot; every unit from U02 on that has a numerical item in `teaches` needs a `compute` problem for it. Tag each problem with 1–4 technique ids from the framework; choose the tags honestly (they are counted). The YAML must parse: quote any string that contains a colon followed by a space, a leading special character, or a `#`.
- Rosetta lines: exactly one line for each Form the registry lists for the unit, beginning with its id and role, e.g. `- F03 (use): …`. A use line states the dictionary to the earlier unit where the Form was forged or last used, naming that unit by title. A seed line shows the pattern without naming the Form to the reader.
- Seed card: at most seven numbered lines, then a `**Drill:**` line.
- Volatile references: any fact that could change within ten years (a measured limit, a record, a project status) must not be typed into the spec; cite it as `{{R:key}}` using a key that exists in 07-frontier/register.yaml (search that file with grep for relevant keys; each entry has key, claim, as_of). Units marked `durable` normally have `none`. Units marked `mixed` or `volatile` should cite the 2–8 register keys that matter most, each on its own line in the Volatile references section with the sentence it supports.
- Physics must be right. Formulae quoted in "Must contain" and seed cards must be correct in the plan's conventions (SI unless the conventions say otherwise for that unit; metric signature (−,+,+,+)).
- British spelling (polarisation, quantisation, centre), matching the registry.

WHEN DONE: run `python3 scripts/validate.py` from spaces/physics/plan and fix every FAIL or warning that names one of your units or problems (ignore messages about other units; other writers are working in parallel on them). Do not edit any file other than your own unit specs.

Reply with at most 120 words: the units written, their word counts, anything you think the registry gets wrong or omits for your units, and any technique from the framework that you expected to use but that does not exist.
