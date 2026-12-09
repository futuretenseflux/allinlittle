# U06 · Chains — last page

## Card added to the Atlas

**Backpropagation (reverse-mode automatic differentiation)** — Given: a calculation built from small steps whose own slopes are known. Shape: the slope of the final number with respect to every input, all at once. Goal: exact slopes, the same as careful hand derivation. Finder: at use, one forward pass to fill values, then one backward pass multiplying local slopes and adding where routes meet, each node visited once. Evidence: agreement with numerical slopes on many checks; the chain rule. **Moved** (from numerical slopes): Finder — slopes are passed back through the calculation instead of measured by rerunning it once per knob.

## Key named here

| Key | Fixed sentence | Picture | Here |
|---|---|---|---|
| K-FOLD, Big from small | Solve the big problem by combining solved smaller ones, each solved once. | A grid of cells, each filled from its neighbours | The backward slope column: each node's slope filled from the slopes of the nodes it feeds. Taught in depth in U11. |

## Recognitions

| Key | One line |
|---|---|
| K-DESCENT, Downhill (taught U03) | "Nudge every knob a little in the direction that lowers the error": `train` is U03's descent loop unchanged; only the source of the slope moved, from paper to `w.grad`. |

## What the Bench gained

`bench.autodiff.Value`, `bench.autodiff.backward_order`, `bench.autodiff.gradient_check`, `bench.descent.train`.

## Exit check

Do these cold. If you can, you may skip the chapter. Worked answers are on a separate page.

1. By the chain rule, give the slope of (3*w*² + 1)³ at *w* = 1, without a computer.
2. For *L* = (*w*·*x* + *b* − *y*)² with *w* = 2, *b* = 1, *x* = 3, *y* = 4, draw the graph and give ∂*L*/∂*w* and ∂*L*/∂*b* by a backward pass.
3. Why must the engine add incoming slopes rather than store them? Give the smallest expression that exposes the difference.
4. A machine has 10,000 knobs. Roughly how many runs of the machine do numerical slopes need per step, and roughly what does one backward pass cost by comparison?
5. Write the multiply method of `Value`, including its backward part, from memory.
