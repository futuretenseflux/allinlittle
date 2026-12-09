# Frontier update procedure

Plan dated 9 December 2026.

The plan separates what lasts from what moves, so that keeping it current means refreshing a set of small dated files and almost never rebuilding a unit.

## Three layers

| Layer | Where | Contains | Changes when |
|---|---|---|---|
| **Durable** | Books 0–VI (37 units) and the durable body of Book VII; bridge units of Ascents | Ideas, derivations, builds. No dates, model names, benchmark numbers or "current best". | A tripwire fires (rare) |
| **Slots** | Marked passages inside Book VII units | Dated statements: what is in use now, a named example, a number, a current open problem | Their card changes |
| **Cards and ladders** | `07-frontier/cards/`, and the ladder section of each Ascent | The dated state of each subfield with sources | On schedule, and before any build that uses them |

`scripts/check.py` enforces the boundary from the plan's side: a unit marked `durable` may not list a frontier card. The builder's rule check enforces it in built content: a durable chapter may not contain a date or a model name.

## Cards

One card per fast-moving topic, 37 at the plan date. Each is a Markdown file with this front matter:

```
id: fc-…
title: …
as_of: 2026-12-09        # date the content was last verified
review_by: 2027-03-09    # as_of plus the interval for its volatility
volatility: fast         # fast = 90 days, medium = 180, slow = 365
feeds_units: [U38, …]    # trunk units with slots filled from this card
feeds_ascents: [A01, …]
source: evidence/research/….md
```

and these sections: State of play · Durable vs moving · Paper ladder · Open problems · Laptop-scale reproductions · Benchmarks and numbers · Watch list · Tripwires · Refresh queries.

Every statement about 2025 or later in a card carries a URL. A statement that could not be confirmed is marked `[unverified]` and may not be used to fill a slot.

## Refreshing a card

Triggered when today is past `review_by`, or when a builder is about to use the card and it is more than 30 days old.

1. **Search.** A research model runs the card's refresh queries and visits its watch list. It reads this year's accepted-paper lists for the card's venues.
2. **Verify.** Each existing claim is re-checked; each new claim gets a URL. Nothing is added from memory.
3. **Classify every change** as one of:
   - **Number**: a benchmark result, a size, a date.
   - **Rung**: a paper that belongs on the ladder, or one that no longer does.
   - **State of play**: the paragraph describing what currently works would now mislead.
   - **Tripwire**: one of the card's listed tripwires has happened, or something has happened that contradicts a durable unit.
4. **Propagate** by the table below.
5. **Stamp** the new `as_of` and `review_by`, and append one line to `07-frontier/changelog.md`: date, card, change classes, what was propagated.

| Change | Card | Built slots | Ascent ladder | Unit spec | Built durable text |
|---|---|---|---|---|---|
| Number | edit | regenerate the slot | — | — | — |
| Rung | edit | — | replace the rung; rewrite its three questions | — | — |
| State of play | edit | regenerate every slot fed by the card | review top three rungs | — | — |
| Tripwire | edit | regenerate | regenerate | open a revision of the named units | rebuild only the affected scenes |

Regenerating a slot means rewriting the text between its markers in the built chapter. The scene around it is untouched, which is why slots are written to stand alone.

## Tripwires

Each card lists two or three developments that would make a durable unit wrong or badly weighted. Examples of the kind: a different architecture displaces the transformer as the default for language; a training signal other than next-token prediction becomes the main pretraining objective; a result in theory explains a puzzle that U27 presents as open.

When a tripwire fires:

1. The refreshing model writes a one-page note: what happened, the evidence, which units and which Must-teach items are affected.
2. The strongest available model reviews the note against the specs and proposes the smallest change: reword an item, change a depth, move an item between trunk and Ascent, or add or retire a unit.
3. Any addition to the trunk must pass the same tests as the original plan: it must carry map items no other unit carries, and its hours must be found by cutting something that the removal test shows is now carrying less. `scripts/check.py` is rerun.
4. The plan's owner approves changes that add or retire a unit. Everything smaller is applied and logged.

## Once a year

1. **Re-audit the map.** Compare `02-map/map.csv` against the current subject-area lists of the main venues and the tables of contents of any new standard textbook. Add new items with a status; re-weight items whose standing has changed. A new weight-3 item with no trunk home is a tripwire.
2. **Re-run the Five Questions test.** Draw a fresh sample of that year's papers and card them by the procedure in `08-quality/checks.md`. If the share that fit cleanly falls materially below the plan-date figure, the Five Questions themselves need revision: that is the one change that would touch every unit.
3. **Re-date the plan** and regenerate `data/` and the check report.

## What this procedure cannot do

It keeps facts current. It does not notice a slow change in what the field considers important unless that change shows up in venue subject areas, ladders or a tripwire. The yearly map audit is the only guard against that, and it depends on the judgment of whoever runs it.
