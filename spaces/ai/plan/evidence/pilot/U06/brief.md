# U06 Chains — build brief (pilot)

Working document, not shown to the reader. Numbers are from `build_log.md` (run files in `runs/`).

## Scene list

| Scene | Beat | Opens on / example | Reader comes to see | Terms defined (defining sentence, abridged) | Picture / instrument |
|---|---|---|---|---|---|
| S1 | 1 | U05 curve fitter and its hand-derived slope; `numeric_slope`'s extra run per knob. Harvests seed `cost-of-slopes`. | Paper and measuring both fail to scale. Opening question. | — | — |
| S2 | 2 | *u* = 3*w* + 1, *L* = *u*², nudges *h* = 0.1, 0.01, 0.001 at *w* = 1 (table), then *w* = 0, 2. | Overall slope (24, 6, 42) = product of stage slopes (3 × 8, 3 × 2, 3 × 14). | composite function: "A function whose input is the output of another function is called a composite function." | table |
| S3 | 3 | Gears picture. (*w*·*x* − *y*)² at *x* = 2, *y* = 3, *w* = 1. | Why rates multiply (a small change is multiplied at each stage); −4 recovered without expanding. Trap: knob vs slope. | chain rule: "This is the chain rule: when one quantity drives a second … the rate of the third with respect to the first is the product of the rates along the chain." | `figures/gears.png` |
| S4 | 4 | *L* = (*w*·*x* + *b* − *y*)² broken into *m*, *a*, *r*, *L*. | Each node knows its own slopes: add 1,1; subtract 1,−1; multiply hands each input the other's value; power *n·u*ⁿ⁻¹. | calculation graph; node; local slopes. | — |
| S5 | 5 | Same graph at *w* = 1.5, *b* = 0.5, *x* = 2, *y* = 4: *m* = 3, *a* = 3.5, *r* = −0.5, *L* = 0.25. | Backward with numbers: ∂*L*/∂*w* = −2, ∂*L*/∂*b* = −1, matching U03 formula and `numeric_slope`. Trap: backward needs forward values. | forward pass; backward pass. | `figures/slope_column.png` |
| S6 | 6 | *w*·*w* at *w* = 3, two shares of 3. | Shares along two routes add (6); product rule as consequence ((*w*+1)(2*w*−1) at 2 → 9); one knob serving many examples. Trap: add, not overwrite. | product rule (maths). | (interactive stepper: `solutions/stepper.py`) |
| S7 | 7 | Stamps on the four-step graph; order L7 r6 a5 m4 y3 x2 b1 w0. Plants seed `graph-order` (reader writes rule). | Reverse stamp order is safe; counts 4 fwd / 15 bwd vs 3 numerical runs; table 1–1,000 knobs; ratio → 4.00. Bill paid. | creation stamp. | `figures/op_counts.png` |
| S8 | 8 | The slope column again. | Each cell filled once from cells after it: K-FOLD named, fixed sentence and picture, pointer to U11. | backpropagation; reverse-mode automatic differentiation. | slope column as K-FOLD grid |
| S9 | 9 | `class Value` with `__init__`, `__repr__`; making two knobs. | A class bundles numbers and behaviour; stamps from a class counter. | class; method; `self`; attribute; default value; f-string; instance. | code block A |
| S10 | 9 | `w * 2.0` → `__mul__`; add/sub/mul/div/pow/neg; reflected methods. | Each special method is one node: value, parents, local slopes. | special method; `isinstance`; reflected method. | code blocks B, F |
| S11 | 9 | A set holding `w` twice. `backward_order`, `backward`. | Visit each node once in reverse stamp order; `+=` is the adding of routes; reset to zero first. Traps: reset; add. | set; `sorted` with `key` and `reverse`; several names at once (`w, b = …`). | code blocks C, D, E |
| S12 | 9 | `gradient_check` on *a*·*a* + *a*. | Engine exact at the current knobs; 20/20 pass; planted `=` bug caught by exactly the 9 reuse tests. Trap: a number, not a formula. | gradient check; returning several things at once. | code block G |
| S13 | 10 | `train`; one-knob fit → 2.015946. | K-DESCENT recognition: only the slope source moved; four machines match closed forms. | — | code block H |
| S14 | 10 (+7) | Timing table 1, 10, 100, 1,000 knobs, seed 7. | Engine overhead is a fixed multiple; numerical grows ~100× per 10× knobs, engine ~10×; crossover between 100 and 1,000. | — | table |
| S15 | 11 | The four kinds of step. | Limits; U07 chance; U08 two new node kinds. | — | — |

## Derivations (in full in chapter S2–S7)

- Chain rule from the table (S2–S3): Δ*u* = 3*h* exactly; Δ*L* = (4 + 3*h*)² − 16 = 24*h* + 9*h*², so Δ*L*/Δ*u* = 8 + 3*h* → 8 and Δ*L*/*h* = 24 + 9*h* → 24 (printed: 8.3, 8.03, 8.003; 24.9, 24.09, 24.009).
- Local slopes (S4): add (1, 1); subtract (1, −1); multiply (other input's value); power *n*·*u*ⁿ⁻¹; divide (1/*o*, −*s*/*o*²) given in S10.
- Two routes (S6): one nudge travels every outgoing line; effects 3*h* + 3*h*; product rule *f*′*g* + *fg*′.
- Order (S7): node made after inputs ⇒ users have larger stamps ⇒ reverse stamp order completes every slope before use.
- Count (S7): forward 2*d* + 1, backward 8*d* + 3 (measured 11, 83, 803, 8,003), numerical (*d* + 1)(2*d* + 1).

## Instruments

- Interactive (spec): text stepper `solutions/stepper.py`, graph *L* = (*w*·*w* + *b*)·*x* at *w* = 3, *b* = 1, *x* = 2; Enter steps forward then node by node backward, printing each share; must make visible: two shares (6 and 6) arriving at *w* and being added (12). Works offline. Not a graphical instrument (see build log G14).
- Static: `figures/gears.png`, `figures/slope_column.png` (also the K-FOLD picture), `figures/op_counts.png`.
- Runnable engine: `bench/autodiff.py` (103 non-blank lines).

## Cards

Final text on `last_page.md` (spec's card, unchanged).

## Term audit

Every technical term and symbol used in chapter, exercises and last page.

| Term / symbol | Status |
|---|---|
| knob, nudge, machine, card, Moved, Atlas, Given/Shape/Goal/Finder/Evidence, at use, before use, the Scatter | ledger: P0 |
| Python, value, integer, float, string, True/False, name, assignment, expression, operator, `**`, function, `def`, `return`, argument, `if`/`else`, `for`/`while`, `range`, list, index, `len`, `append`, module, `import`, bench package, f(x) notation, graph of a function, test, `print`, `abs`, `max` | ledger: U01 (`print`, `abs`, `max`, `float()` not listed verbatim; assumed — build log G6) |
| *ŷ*, *w*, *b*, example, data table, *x*⁽ⁱ⁾, *y*⁽ⁱ⁾, *N*, error, squared error, Σ, mean squared error, *L*(*w*), seed, plot | ledger: U02 |
| slope, derivative, d/d*w*, partial derivative, ∂, gradient descent, learning rate *η* (`lr`), step, closed-form solution, numerical slope check (`numeric_slope`), power rule, sum rule | ledger: U03 |
| vector, **w**, **x**, linear model, gradient, NumPy, array, shape | ledger: U04 |
| matrix, normal equations, least squares, polynomial (power) features, degree, `X @ W.T`, `np.linalg.solve`, multiplication count | ledger: U05 |
| composite function | introduced here: S2 |
| chain rule, d*L*/d*u* · d*u*/d*w* | introduced here: S3 |
| calculation graph, node, local slope, link (between a node and an input), route | introduced here: S4 |
| forward pass, backward pass | introduced here: S5 |
| product rule | introduced here: S6 (spec `maths_introduced`, not in `introduces`) |
| creation stamp, backward order, arithmetic-operation count | introduced here: S7 |
| backpropagation, reverse-mode automatic differentiation, Big from small (K-FOLD) | introduced here: S8 |
| class, method, `self`, `__init__`, attribute, instance, class counter (`Value.made`), default argument value, f-string with `:.6g`, `__repr__` | introduced here: S9 (only class and method are in spec `introduces`) |
| special method, `__add__`/`__sub__`/`__mul__`/`__truediv__`/`__pow__`/`__neg__`, reflected methods `__radd__` etc., `isinstance` | introduced here: S10 (only special method in spec) |
| set, `set()`, `.add`, `in` (membership), `sorted` with `key=` and `reverse=`, several names at once (`w, b = …`) | introduced here: S11 (only set in spec) |
| gradient check, returning several values at once | introduced here: S12 |
| Downhill (K-DESCENT) | ledger: U03 (recognised S13) |
| ms (milliseconds), processor core | introduced here: S14 (plain-word gloss) |
| keyword argument `seed=2` | ledger: U02 (assumed from `bench.scatter.line`, G6) |

## Coverage table

| Must-teach item (depth) | Scene | Exercise |
|---|---|---|
| 1 function inside a function as a table of numerical slopes (derive) | S2 | E1 |
| 2 chain rule stated after table, justified by following a change (derive) | S3 | E1 |
| 3 calculation graph; local slopes for add, multiply, power (derive) | S4 | E2 |
| 4 forward and backward by hand with numbers (derive) | S5 | E2 |
| 5 two routes add; product rule (derive) | S6 | E2 (part 4), E3 (reuse tests) |
| 6 backward order by reverse stamp; cost vs numerical (derive by counting) | S7, S14 | E2 (counts), E4 (timing) |
| 7 Python: class, stored values, methods, special methods, set (build) | S9–S11 | E3 |
| 8 scalar reverse-mode engine ~100 lines (build) | S10–S11 | E3 |
| 9 gradient check against numerical slopes (build) | S12 | E3 |
| 10 retrain every earlier machine (build) | S13 | E4 |
| 11 backpropagation as first K-FOLD (meet) | S8 | — (card and Key on last page) |
| Seed `graph-order` planted | S7 (reader writes the rule) | — |
| Seed `cost-of-slopes` harvested | S1 (explicit "we have met this bill before, in U03"), paid off in S7 | E4 |
| Recognition K-DESCENT | S13 | E4 |

## Exercise atoms check

E1 R4 D1 · E2 D1 D6 R4 · E3 I1 I2 G2 G1 · E4 I5 X1 D6 R4. Matches spec.
