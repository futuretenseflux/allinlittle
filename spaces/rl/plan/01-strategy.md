# Strategy

The expensive part of a new algorithm is often deciding which earlier result still applies. Give the reader practice making that decision. For each method recover the objective, data law, learned functions, estimator, update, regularizer, search and computational costs. The writer tracks all eight. The page develops only the differences that change a prediction.

## Twelve recurring operations

| Key | Operation | First home |
|---|---|---|
| B01 | Estimate an expectation | R01 |
| B02 | Factor a path | R03 |
| B03 | Condition on the next step | R03 |
| B04 | Bootstrap a tail | R04 |
| B05 | Differentiate a log probability | R09 |
| B06 | Subtract a baseline | R09 |
| B07 | Change the sampling law | R10 |
| B08 | Share parameters | R05 |
| B09 | Tilt a distribution | R11 |
| B10 | Price a constraint | R11 |
| B11 | Update a belief | R02 |
| B12 | Improve by search or evaluation | R03 |

B12 begins with exact policy improvement. Search in R08 adds a finite simulation budget. By R16 the same budget can buy more continuations or better selection. At each return show what assumption changed. The names are internal handles. As the [Mathematics plan](../../mathematics/plan/README.md) records, naming a move alone has no demonstrated saving.

## Three comparisons that must survive compression

* **Changing a target.** Freeze one trajectory. Compare a sampled next action, a policy average and a maximum. Keep the bootstrap location visible. Later separate selection and evaluation to isolate maximization bias. A return distribution adds information that no adjustment of that location can recover.
* **Changing a sampling law.** Distinguish the law in a log, the snapshot used to collect an optimization batch, the candidate being evaluated and a reference that penalizes drift. Make the reader name the two laws in every ratio. Return to this distinction when rollout workers lag.
* **Changing a baseline.** Use exactly the same responses for a learned value, a leave-one-out mean and a group mean. First remove scaling, then change it alone. Compare inclusion of the current sample, prompt weighting, response weighting and loss reduction separately. Require a case where two choices give different updates.

## Keep the examples small

The Bench grows from a two-arm sampler into an enumerable wait-or-stop chain. Add shared features, then a mistaken transition. Use a depth-three binary tree for exact sequence gradients, policy ratios, verifier errors and search. A hidden bit with a paid observation tests memory. A scalar plant and a cyclic game expose the limits of the discrete single-agent example. Never stretch one environment past the point where it proves the claim.

## What may be cut

Delete a repeated derivation only when the earlier one is in the prerequisite closure and its assumptions still hold. Replace a variant by its parent, changed operation and a case distinguishing their predictions. Preserve qualifications and counterexamples. Keep the unsuccessful calculation when it shows why the next step is needed. Require an independent reader to reconstruct the method before accepting the cut.
