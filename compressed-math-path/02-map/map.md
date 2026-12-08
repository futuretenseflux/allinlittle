# The map of mathematics: what is kept, merged and cut

The plan is measured against a map it did not draw. This document says what the map is, what
the plan does with every part of it, and how to check each claim. All numbers come from
`python3 tools/checks.py` (report: `06-quality/reports/structure-report.md`).

## 1. Three external yardsticks

| Yardstick | What it is | File | Use |
|---|---|---|---|
| **Syllabus map** | 4,157 items in 17 areas, compiled from published qualifying-examination and first-year graduate syllabi, plus school curricula: 3,020 concepts and results, 627 techniques, 510 problem types. Each has a level (L3 reconstruct, L2 use, L1 recognize) and a rough frequency. | `items.tsv`; sources per area in `sources/` | the denominator for coverage and for the removal test |
| **Subject classification** | MSC 2020: 63 two-digit classes and 519 three-character classes | `msc2020.tsv`, `msc2020-coverage.tsv`, `msc-summary.md` | breadth: is any part of mathematics missing altogether? |
| **The canon** | 550 chapters of 40 standard textbooks, from school algebra to graduate texts | `canon/CW1.tsv`, `CW2.tsv`, `CW3.tsv` | shows what the usual route teaches and where each chapter went |

The 17 areas: school mathematics (SCH), algebra (ALG), real and functional analysis (ANA),
complex analysis (CPX), topology (TOP), differential geometry (GEO), dynamics and ordinary
differential equations (DYN), partial differential equations (PDE), probability (PRB),
statistics (STA), number theory (NTH), algebraic geometry (AGE), combinatorics (CMB), logic
(LOG), theoretical computer science (TCS), numerical analysis (NUM), applied mathematics (APM).

## 2. What happened to every item of the syllabus map

Every one of the 4,157 items has exactly one status. `coverage.tsv` lists them all;
`dispositions.tsv` gives the reason for each item that is not fully taught in the trunk.

| Status | Items | Share | Meaning |
|---|---|---|---|
| **trunk** | 3,584 | 86.2% | taught in a trunk unit at the item's level; the unit's spec claims it |
| **partial** | 222 | 5.3% | taught in the trunk one level lower than the map asks |
| **ladder** | 216 | 5.2% | taught in a ladder rung of the canopy, not in the trunk |
| **excluded** | 135 | 3.2% | not taught; a reason is recorded for each |
| unresolved | 0 | 0% | |

By level, which is the figure that matters most: of the 2,107 items the map sets at **L3**,
2,032 (96%) are taught at L3 in the trunk, 45 are taught at L2, 30 are in ladders, and none is
excluded.

By area:

| Area | Items | trunk | partial | ladder | excluded | trunk share |
|---|---|---|---|---|---|---|
| School mathematics | 419 | 382 | 5 | 0 | 32 | 91% |
| Algebra | 306 | 297 | 4 | 3 | 2 | 97% |
| Real and functional analysis | 302 | 297 | 4 | 0 | 1 | 98% |
| Complex analysis | 202 | 188 | 7 | 1 | 6 | 93% |
| Topology | 200 | 175 | 12 | 10 | 3 | 88% |
| Differential geometry | 221 | 213 | 6 | 2 | 0 | 96% |
| Dynamics and ODE | 211 | 199 | 7 | 4 | 1 | 94% |
| PDE | 250 | 209 | 17 | 14 | 10 | 84% |
| Probability | 246 | 201 | 20 | 10 | 15 | 82% |
| Statistics | 236 | 122 | 33 | 66 | 15 | 52% |
| Number theory | 240 | 202 | 18 | 16 | 4 | 84% |
| Algebraic geometry | 228 | 171 | 12 | 42 | 3 | 75% |
| Combinatorics | 272 | 241 | 8 | 9 | 14 | 89% |
| Logic | 211 | 140 | 32 | 23 | 16 | 66% |
| Theoretical computer science | 205 | 156 | 25 | 11 | 13 | 76% |
| Numerical analysis | 203 | 202 | 1 | 0 | 0 | 100% |
| Applied mathematics | 205 | 189 | 11 | 5 | 0 | 92% |

The three low rows are deliberate and are the plan's stated trade-off: statistics, logic and
algebraic geometry beyond curves are taught in the trunk to the breadth a research
mathematician carries, and to specialist depth only in their ladders (D-ST, D-LO, D-AG).

### What is cut, and why

The 135 excluded items fall into four kinds. Every one has its own line in `dispositions.tsv`.

| Kind of cut | Examples | About how many |
|---|---|---|
| School drills and tricks with no later use | trigonometric substitution, special factoring tricks, modeling drills | 32 |
| Specialist topics of low frequency (in 0 to 2 of the syllabi sampled) | two-cardinal theorems, stationary sets, wreath products, niche data structures | about 70 |
| Topics that are one exercise away from something taught | renewal theorem from the strong law, Brownian bridge from Brownian motion | about 20 |
| Topics replaced by a more useful equivalent | existence of fundamental solutions in general, replaced by explicit ones | about 13 |

The counts by kind are my reading of the reasons, not a computed figure.

### How the 813 hard cases were settled

After the unit specs were written, 3,344 items were claimed by a spec. The other 813 were
audited one by one by helper models against the specs. They found 186 already taught (and
now claimed), 242 taught below level, 214 in ladders, 133 safely excluded, and **38 holes**:
items that should be taught and were not. All 38 were then repaired or decided: 28 by adding
teaching to 11 trunk units, 5 in two shared rungs, 3 kept at a lower level, 2 excluded with
reasons. The repairs raised planned hours from 1,628 to 1,642. Each decision is a line of
`dispositions.tsv`; the auditors' notes are in `07-working-notes/`.

## 3. What is merged

Merging, not cutting, is where most of the saving comes from. The crosswalk of 550 chapters
from 40 standard textbooks records where each chapter went:

| Fate of a textbook chapter | Chapters | Share |
|---|---|---|
| kept: taught in one unit much as the book has it | 234 | 43% |
| merged: fused with chapters of other books into one unit | 170 | 31% |
| demoted: taught at a lower level than the book gives it | 52 | 9% |
| ladder: moved out of the trunk into a rung | 41 | 7% |
| cut | 53 | 10% |

The chapter lists were written by helper models from memory of the books' contents; treat
single rows with care and the proportions as indicative.

The main fusions, each of which removes a repeated course:

| Usual route | In this plan | Where |
|---|---|---|
| Calculus, then real analysis, then advanced calculus | one pass: limits in metric spaces, the derivative as a linear map | Book 4 |
| Matrices, then linear algebra, then modules and operators | linear algebra before calculus; modules as the same theory over a ring | Books 3 and 5 |
| School probability, then calculus-based, then measure-theoretic | counting chances once in Book 1, then measure and probability as one subject | Book 6 |
| Riemann integral, then Lebesgue integral | one extension from step functions, done twice with the same move | T04.06, T06.02 |
| Complex analysis; then topology of covering spaces; then Riemann surfaces | one Book | Book 7 |
| Functional analysis apart from differential equations | taught together with the equations that created it | Book 9 |
| Algebraic number theory apart from algebraic curves | one dictionary, taught side by side | Book 10 |
| Numerical methods as a separate course | the computational side of each theory where it arises, then gathered | T09.11, T09.12, T09.16 |

## 4. Breadth against the subject classification

Of the 63 two-digit MSC classes: 46 are taught in the trunk (41 of those also carried to the
frontier by a destination), 9 only in ladders, 3 only pointed to from a destination's frontier
map, and 5 excluded (general, history, education and similar). Of the 519 three-character
classes: 238 trunk, 131 ladder, 108 pointer, 42 excluded.

The thinnest parts, by the count of "pointer" classes: continuum mechanics (MSC 74, 76, 78,
80), universal algebra and lattices (06, 08), the fringes of ring theory (16), integral
equations and summability (40, 45), and statistics (62). Our copy of the MSC table lacks about
ten three-character classes and paraphrases the titles; the judgments rest on unit titles and
keyword search, not on a full reading of each unit.

## 5. The removal test

**Units.** For every trunk unit a script lists the map items only that unit teaches and the
units that depend on it (`06-quality/reports/removal-units.tsv`). A unit with neither can be
removed at no cost. One unit fails the test: **T12.05, The architecture of mathematics**, the
closing unit. It teaches no map item and nothing depends on it. It is kept, at 8 hours,
because it is where the 24 moves and 14 dictionaries are gathered and the reader chooses a
destination; this is a decision for the plan's owner (see the entry document).
Two units were split and none merged as a result of writers' reports.

**Problems.** A problem is cut when it only applies techniques that at least three other
problems already exercise, its beat keeps another problem, nothing else in the unit refers
to it, and the unit keeps at least nine problems. The test cut **32 of 1,410** problems; they
were moved to `04-units/reserve-problems.md` as stock for the optional gauntlets. A further
74 meet the tag condition and were kept for one of the other three reasons. Problems with a
story role (discover, forge, connect, probe) are never candidates.

**Techniques.** Of the 1,057 technique and problem-type items the trunk claims, a first count
found 54 that no problem exercised. A helper went through them: 30 were in fact exercised by
an existing problem and are now tagged, 23 were added to a problem by one clause, and one
(the rising-sun lemma) has no problem (`06-quality/reports/unexercised-resolution.tsv`).

## 6. How to challenge the map

- Disagree with an exclusion: find its line in `dispositions.tsv`, change the status, and run
  `python3 tools/checks.py`; the item shows as unresolved until a spec claims it.
- Disagree with a level: edit the level in `items.tsv`; the report shows every unit that now
  teaches it too low.
- Add a syllabus: append items to `items.tsv` with new ids; unclaimed items are listed.
