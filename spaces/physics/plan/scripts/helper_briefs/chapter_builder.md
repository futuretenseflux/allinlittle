# Brief for a chapter builder (physics space)

You are writing one chapter of *All Physics in Little*, a web-app book in the repository at /home/claude/allinlittle. Other books in the same series already exist; yours must look and read like them.

## Read, in this order

1. `AUTHORING.md` (repository root): page format, voice, the `:::` block syntax, figures, widgets. **It governs page format, length, spelling (American) and syntax.** Where the physics plan's own guide says otherwise (its word budgets, its British spelling, its "Before reading on" convention for problems), follow `AUTHORING.md`.
2. Two model chapters, to match grain and syntax: `spaces/mathematics/content/T01.01/` (all pages) and `spaces/rl/content/R01/` (at least pages 01, 05 and 10).
3. Your unit's builder pack: `spaces/physics/plan/data/briefs/{UNIT}.md`. It holds the unit spec (what the chapter must contain, its arc, its problems, its seed card), exactly what the reader knows on arrival, the shared conventions, the build procedure and the readability test. **It governs content.** Every item in the spec's "Must contain" and the unit's "Teaches" line must be in the chapter; nothing a reader has not met may be used without being taught.
4. `engine/src/draw.mjs` for figures.

## Write

- Pages: `spaces/physics/content/{UNIT}/NN-slug.md`, 8 to 11 pages, 350 to 550 words of narrative each, 3,500 to 4,500 words in all (AUTHORING's density rule). Page 1 opens with the `:::gate` (built from the spec's three gate problems, with answers) and its first paragraph opens on a plain word. The last page ends on the spec's hand-off into the next chapter, then a `:::ledger` built from the seed card (the ledger is where the seed card's lines and its Drill appear, in prose).
- Problems: every problem in the spec appears as a `:::try` block with the spec's id (e.g. `P3`), hints, a complete `:::solution` and a `:::taught` line, placed at the beat the spec names, ideally ending a page so the next page can use its result. Keep a problem's answer off its own page. `answer=` only where a short checkable answer exists. An `experiment` problem gives a setup that makes its accuracy reachable with household objects and a phone; a `compute` problem uses a `:::python` block that runs as written with only the standard library and `math` (the reader has never programmed).
- Figures: use ` ```fig ` figures where the spec's Artifacts call for a diagram; colors carry meaning as AUTHORING says. Do not write new widgets.
- Names: refer to other chapters by title, never by code (no "U02", "beat", "spec", "Form", "F18" in the reader's text). The plan's vocabulary (Forms, Cast, the Sun question) shapes the chapter but is never named as such; the Sun beat is told as physics.
- Every number in the text and solutions must be recomputed in Python before you finish.

## Check

Run `node engine/build.mjs` from the repository root; it must print no ERROR for your files. Fix anything it reports.

## Record

Write `spaces/physics/plan/08-quality/builds/{UNIT}/build_log.md`: page list with word counts; how each Must-contain item and each problem is placed; every departure from the spec and why; anything the pack lacked or left ambiguous; proposed corrections to the spec.

Do not edit any file outside `spaces/physics/content/{UNIT}/` and `spaces/physics/plan/08-quality/builds/{UNIT}/`.
