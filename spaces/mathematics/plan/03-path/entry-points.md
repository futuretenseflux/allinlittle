# Entry points

The path starts from school arithmetic, but a reader who knows more should not start there.
Two mechanisms let a reader start further in without losing what the skipped Books would
have given.

## 1. Gates: skipping one unit

Every unit opens with a gate of three to five questions. A reader who can answer them all skips
the unit; its ledger ("Leaves the reader with") is added to their state as if read. Gates are
cheap, so a reader in doubt should take the gate and not guess.

## 2. Bridges: skipping whole Books

A reader who skips Books by gate still lacks the path's own code: the names of the moves, the
cast, the conventions, and the definitions in their lasting form. A bridge is a short unit that
supplies exactly this. There are three.

| Entry | For a reader who | Reads | Then starts at | Hours before first new Book |
|---|---|---|---|---|
| E0 | can do whole-number arithmetic | nothing extra | T01.01 | 0 |
| E1 | has completed school mathematics up to the threshold of calculus | Bridge B1, then six units school does not teach | Book 3 | about 80 |
| E2 | has calculus and matrix algebra as a scientist or engineer uses them, with little proof | Bridge B2 (which contains B1), then the proof units and the rigorous core of Books 3 and 4 by gate | Book 5, or Book 3 where gates fail | about 130 |
| E3 | holds a mathematics degree | Bridge B3, then any unit of Books 1 to 5 whose gate they fail | Book 6, or wherever gates fail | about 15 to 60 |

Specs: `04-units/bridges/`.

### Units a late entrant should not skip without taking the gate

School and university courses usually omit what these units teach, so even a well-prepared
reader should expect to read them:

- **E1:** T01.07 Clock arithmetic; T01.09 Polynomials, the other integers; T01.10 Sets, maps and
  infinity; T02.06 Symmetry; T02.07 Linear maps of the plane; T02.08 Other geometries.
- **E2:** the six above; then T01.04 to T01.06 if proof is new; T03.02 and T03.03 (vector spaces
  in general, quotients and duals); T04.01 to T04.03 (real numbers, limits, compactness);
  T04.08 and T04.09 (function spaces, inverse and implicit functions).
- **E3:** T03.03 (universal properties, exact sequences); T05.10 to T05.13 (representations,
  tensor products, categories) if the degree omitted them; any unit whose gate is failed.

## 3. Reading for one field only

A reader who wants one destination need not read the whole trunk.
`python3 tools/path.py D-XX` prints the smallest set of trunk units and rungs that reaches the
destination's frontier units. Typical figures are in `06-quality/reports/structure-report.md`,
section G: most destinations need between half and three quarters of the trunk.

## 4. Reading two Books at once

Books 4 and 5 do not depend on each other after Book 3; nor do Books 6 and 7 once their own
prerequisites are met. A reader who likes variety can alternate units between two such Books.
The recommended line is still one Book at a time, because each Book is written as one story.
