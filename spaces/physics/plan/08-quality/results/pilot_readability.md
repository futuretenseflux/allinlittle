# Pilot builds and the first runs of the readability test

Run on 20 December 2026, during planning. Purpose: to test the pipeline (spec → pack → build → cold read → expert read → revise), not to produce finished units.

## What was built

| | U02 *Change* | U29 *Two states* |
|---|---|---|
| Why this unit | The reader with least behind them: school arithmetic and U01. | The plan's least conventional entry into a subject: quantum mechanics through two-state systems. |
| Part built | Beats 1–4 of 8 (to free fall) | Beats 1–4 of 7 (to spin precession) |
| Builder | Claude Opus, given only the unit's pack | same |
| Length | 6,051 words, then 6,460 after revision | 6,091, then 6,478 |
| Cold reader | fresh Claude Haiku, given the reader's state and the text | fresh Claude Sonnet, same |
| Expert reader | fresh Claude Opus, given text and solutions | same |

Everything is kept: `08-quality/results/pilot/U02/` and `/U29/` hold the builder's brief, the draft, solutions, build log and reader reports; `pilot/round1/` holds the first drafts and first reports.

## Results

| | U02 round 1 | U02 round 2 | U29 round 1 | U29 round 2 |
|---|---|---|---|---|
| Cold read: undefined (U) | 2 | 3 | 6 | 5 |
| Cold read: jump (J) | 8 | 14 | 17 | 7 |
| Cold read: problem cannot be done (P) | 1 | 0 | 1 | 0 |
| Cold read: why (W), ambiguous (A), long (L) | 3, 6, 2 | 3, 6, 0 | 2, 13, 1 | 3, 9, 3 |
| Embedded problems solved by the cold reader from the text | all | all | all but the hands-on measurement | all but the hands-on measurement |
| Expert read: errors of physics or mathematics | 5 | 3 | 6 | 3 |
| Verdict | fail | fail | fail | fail |

Between rounds each builder accepted and fixed almost every finding (U02: all but one; U29: all, three only partly).

## What this shows

1. **The test finds real defects.** Examples a builder had missed after its own self-check: position stated as ½gt² without the release conditions; "integrating a velocity gives a distance" in a unit that also throws a ball upward; a relative phase called "global"; the claim that g = 2 needs relativity; a rule for the state after measurement that fails for the text's own circular analyser; figures cited but absent.
2. **One revision is not enough, and the count of findings does not fall to zero.** Unsolvable problems went from one to none in both units and expert-found errors roughly halved. The cold reader's jump count fell in U29 and rose in U02, because each round uses a fresh reader who reads differently and because the second U02 reader marked many small jumps it graded "low". Neither unit passes after two rounds.
3. **Revision introduces errors.** Two of the three round-2 expert findings in U29 were in sentences written to answer round-1 findings.
4. **The builders' logs were the most useful output.** They exposed faults in the specs and the pack that no reading of the specs had: a gate problem that asked for exactly what the text had just derived; an experiment whose stated accuracy needed a setup the spec did not give; a derivation picture that gave away the next problem's answer; a problem placed in a beat before its tools; a symbol clash (`g` as a function and as gravity); technique tags and section numbers in the pack that the builder could not interpret; ledger items too coarse to tell whether "slope" was known; small tools (Cauchy–Schwarz, the matrix exponential) that no ancestor teaches; and a word budget for U02 that the first half had already exceeded.

## What was changed because of it

- **Readability test** (`08-quality/readability_test.md`): findings are now graded blocking or minor and the pass rule is "no blocking U, J or P", since a fresh reader always finds something; figures or their descriptions must be in the text the cold reader sees; the expert read is repeated after every revision.
- **Conventions**: how problems appear in the reader's text; no problem may ask for what the text has just derived; a check for the reader at least every 600 words; notation for one-dimensional motion before vectors; `u`, `w` for generic functions; how to treat coarse ledger items.
- **Builder's guide**: small tools may be taught locally and logged, larger gaps stop the build; one-line checks are planned in the brief.
- **Spec template and all 62 specs** (fix round): the three rules for problems above; U02 and U29 corrected for every fault their builders reported.
- **Pack generator**: parts lettered so they cannot collide with the conventions' numbering; technique names listed; the Ladder list added to U62's pack.
- **Registry**: U02 raised from 22 to 26 hours.

## What it does not show

Two half-units of 62 were built. Neither was revised to a pass. The readers were models: they catch what is visible on the page and say nothing about whether a person would learn from it, how long it would take, or what they would remember. The U02 experiment (filming a falling ball) was specified and its arithmetic checked, but nobody filmed anything; the example readings in the draft are invented and the draft says so in its log.
