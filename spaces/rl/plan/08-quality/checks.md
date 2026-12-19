# Quality checks

Run `python3 scripts/check.py` from the plan. It checks the outline against the specs, earlier dependencies, Key availability, unique inventory and project ownership, core budgets, chapter packet inputs and relative links. A clean run establishes structure only.

| Review | Acceptance evidence |
|---|---|
| Mathematical | Rebuild the proof from the preceding ledger. Check domains, integrability, support, conditioning, indexing, gradient stops and objective signs. Provide a finite countercheck and a failure case. |
| Implementation | Compare one deterministic update to hand arithmetic, then a seeded distribution to an exact oracle where possible. Include degenerate groups, zero support, time limits and missing observations. |
| Coverage | Every distinct mechanism explicit or recoverable. For a claimed compression, exhibit the surviving location and reconstruct the changed prediction. |
| Evidence | Trace numerical and historical claims to the version actually read. Identify unknowns and keep contradictory results. |
| Transfer | Give a new method without its name. Require objective, law, update, failure prediction and a discriminating experiment. |
| Integration | Run `npm run build`, `npm start` and, with Playwright installed, `npm run check -- - index.html rl/index.html` from repository root. Add each newly authored page to the checks. |

[Readability trial](readability-test.md) · [Open risks](weaknesses.md)

## R01 · Learning from consequences

From `spaces/rl/` run `python3 -m unittest bench.test_samples`, then `python3 -m bench.samples --seed 2026 --batches 10000`. With ten independent draws, enumeration gives mean 1, variance of the mean 1.9 and an empty fraction of about 0.598737. The seeded simulation gives 0.9988, 1.908799 and 0.6001. Copying the rows tenfold must preserve each batch mean exactly.

On the reader, reveal the sampling distribution after predicting the empty fraction, change the batch size and take another sample. Check the exercises with hints closed and after showing the solutions. Open the AI space and return to the RL cover to check that the reading position stays with its book.
