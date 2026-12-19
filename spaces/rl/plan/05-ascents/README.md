# Six Ascents

Optional paths from the trunk to a recent paper. Each has three rungs. First reproduce the small mechanism exactly. Then reproduce a published comparison or document which scale assumptions prevent it. Finally vary one assumption and defend the result against a competing explanation. Use R23’s reporting standard and R24’s independent replication test. A negative result with a precise scope is a valid destination.

## A01 · World models and exploration

Leave after R07, R08. Does more imagination help if the dynamics are wrong at a rare state?

Fit two models with matched one-step error and different error on the best path. Compare true and imagined returns by horizon. Search depth, initial state coverage and model capacity change together.

Read [F01](../07-frontier/cards/F01.md) and the newer comparison side by side. Identify the first assumption under which their predictions diverge.

## A02 · Policy optimization for language

Leave after R13, R14, R15. Does the advantage estimator or the allocation of samples explain the gain?

Reconstruct a group update on eight binary prefixes. Change grouping, reward scaling and loss reduction one at a time. Match both tokens and prompts in separate runs. Discarding constant groups quietly changes the prompt mix.

Read [F02](../07-frontier/cards/F02.md) and the newer comparison side by side. Identify the first assumption under which their predictions diverge.

## A03 · Reasoning and tool use

Leave after R16, R17. When is another search call worth more than another completion?

Train a controller with a noisy lookup and a fixed budget. Compare no lookup, fixed lookup and adaptive stopping on held-out queries. An improved retrieval service or answer extractor can move the score independently of the policy.

Read [F03](../07-frontier/cards/F03.md) and the newer comparison side by side. Identify the first assumption under which their predictions diverge.

## A04 · Embodiment, interaction and safety

Leave after R18, R19, R20. Will a feedback policy stay inside its cost budget when another controller changes?

Add delay and a second controller to a simulated plant. Compare feedback with fixed chunks across held-out partners and measure the failure tail. Average return can hide infrequent constraint violations. Separate simulated findings from physical validation.

Read [F04](../07-frontier/cards/F04.md) and the newer comparison side by side. Identify the first assumption under which their predictions diverge.

## A05 · Scaling and delayed experience

Leave after R10, R12, R21. How much policy lag can an estimator tolerate?

Inject geometric queue delays at fixed collection rate. Compare corrected and uncorrected gradients to on-policy enumeration. Track throughput and effective sample size. Numerical differences can resemble stale weights. Recompute a zero-delay baseline.

Read [F05](../07-frontier/cards/F05.md) and the newer comparison side by side. Identify the first assumption under which their predictions diverge.

## A06 · Evidence and scientific discovery

Leave after R22, R23, R24. Does search teach a new strategy or increase the frequency of one already sampled?

Predefine strategy equivalence on short verified programs. Vary sampling effort, hold the checker fixed and report bounds on unseen behavior. Finite non-observation cannot prove impossibility under the base model.

Read [F06](../07-frontier/cards/F06.md) and the newer comparison side by side. Identify the first assumption under which their predictions diverge.

## Make another

Choose a pending question, attach its minimal prerequisite closure, find a case with an exact answer, and pair a primary result with an independent test. Specify a stop condition and a feasible compute ceiling before training.
