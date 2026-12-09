# Bench interface

One entry per function or class in `bench/`, appended by each builder at release (Stage 5 of the builder's guide): the signature, one line on what it returns, and the unit that added it. Builders of later units read this file to call earlier code correctly.

No unit has been built yet, so this file is empty apart from the entries fixed by the pilot build of U06 (`evidence/pilot/U06/`), which are provisional until U01–U05 are built.

| Unit | Signature | Returns |
|---|---|---|
| U06 | `Value(data)` with `+`, `-`, `*`, `/`, `**` (fixed power), `.backward()` | a node holding `.data` and `.slope` |
| U06 | `backward_order(root)` | the nodes reachable from `root`, latest-created first |
| U06 | `gradient_check(expr, knobs, h=1e-6)` | the largest disagreement between engine slopes and two-sided numerical slopes |
| U06 | `train(loss_fn, knobs, lr, steps)` | the list of loss values, one per step; `knobs` are updated in place |
