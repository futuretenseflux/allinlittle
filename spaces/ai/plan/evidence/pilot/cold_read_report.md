# U06 cold-read report

Reader: as described in cold_read_pack.md. Source read: U06/chapter.md, in order. Only the three files named in the instructions were opened.

## Stuck points

Categories: (a) term, symbol, notation or construct not in the pack and not defined earlier; (b) a step does not follow from the pack and chapter so far; (c) the chapter refers to something the reader has not seen; (d) a number, output or claim with no traceable source; (e) a sentence that reads two ways where the difference matters.

| # | Sentence (quoted) | Cat. | What the reader needs to get past it |
|---|---|---|---|
| 1 | "The program that makes this table is in the build notes; here is what it printed for *w* = 1." | (c) | The build notes are not available to the reader. The table can be checked by hand (u = 3w + 1, L = u² at w = 1, h = 0.1 gives 2.49 and 8.3), so a hand check or the program's code is needed. |
| 2 | "We recognise that last line. It is the Key we met in U03, Downhill." | (c) | "Key" is not in the pack. Needs a plain-words gloss: the update that moves each knob by minus learning rate times its slope. |
| 3 | `i += 1` (backward_order, first used here), `node.parents[i].grad += ...`, and `w.data -= lr * w.grad` | (a) | The `x += y` and `x -= y` shorthand is not in the pack. The chapter explains `+=` only later ("The += on that line is the adding of routes"). Needs: `x += y` means `x = x + y`, stated before first use. |
| 4 | Indented `def __add__`, `def __mul__`, `def __pow__`, `def backward(self)` etc. | (a) | The chapter does not say these blocks go inside the `class Value:` body as methods. Needs one sentence saying so, and that `backward` is added to the same class. |
| 5 | `xs, ys = line(20, 2.0, 0.0, 0.1, seed=2)` | (a) | `seed=2` is keyword-argument syntax, not taught. The third argument (0.0) is not explained, and `line` is not imported in the code shown (the starter imports `numeric_slope` from `bench.check`). Needs the signature of `bench.scatter.line` and the import line. |
| 6 | "The full function is in `bench/autodiff.py`" and `gradient_check(shared, [1.639, 1.31])` | (c) | `bench/autodiff.py` and `gradient_check` are not in the pack's Bench list. Needs the function's signature and return values stated, or the code. |
| 7 | The comparison fragment: `if abs(engine[i] - numeric[i]) > tol * max(1.0, abs(numeric[i])): ...` | (c) | `knobs`, `engine`, `numeric` and `tol` are never defined in the chapter, and no enclosing `def` is shown. Needs the full function or the names defined. |
| 8 | "Our version measures a little to each side of each knob ... using the same difference quotient `numeric_slope` uses" | (e) | Two-sided and one-sided difference quotients are both possible. The chapter earlier describes `numeric_slope` as one-sided ("again at a nearby one"), yet says the same quotient is used. Needs: which quotient `numeric_slope` uses. |
| 9 | "reports whether every pair agrees to six decimal places" | (e) | The code tests `abs(diff) > tol * max(1, abs(numeric))`, which is relative, not "six decimal places" in absolute terms. Needs the value of `tol` and whether the test is relative or absolute. |
| 10 | `shared(k)` uses `k[0] * k[1]` on plain numbers, then "The engine says 6.9353758 and 8.67716102" | (b) | Nothing shows how `gradient_check` turns the plain knob list into `Value`s, calls `backward`, and returns engine slopes. The step from `shared` to the engine's slopes does not follow from what is shown. |
| 11 | "In the exercises the engine is run against twenty expressions ... nine of them with a node used along more than one route ... catch it in exactly those nine and miss it in the other eleven." | (c) | The only exercise the reader has seen is U06-E1, which contains none of this. The twenty expressions and the mutant test are not given. Needs the test list, or the claim taken as unverified. |
| 12 | "The closed form for this machine, the sum of *x* times *y* over the sum of *x* squared, gives 2.015946 as well." | (d) | The closed form is not derived in the chapter. The data (`line(20, 2.0, 0.0, 0.1, seed=2)`) are not reproducible from the chapter. Needs the derivation (set the slope to zero, a pack idea) and the data, or the code. |
| 13 | Four machines' results: "finishes at *w* = 1.557699 and *b* = 0.514293", "0.986525, −2.044201, 0.445862 and 0.317094", "−1.931956, 0.009118, 0.43168 and 0.973486" | (d) | These depend on seeds 3 to 5, data generators and step counts, none shown. No way to check them from the chapter. Needs the run code and seeds, or a statement that these are reported results. |
| 14 | Timing table ("on one processor core") and "never differ by more than 0.0000005" | (d) | No processor, language version, or timing method is given, so the numbers cannot be reproduced. The 0.0000005 agreement claim has no stated test. |
| 15 | Counting table: "Counting operations in the graph the engine builds" for d inputs with 3, 21, 201 and 2,001 forward operations | (b) | The counting rule is not stated. The reader can reach 2d + 1 (d multiplies, d − 1 adds, one subtract, one square) and 8d + 3 backward operations, but must infer the formula to get the 100 and 1,000 rows. |

Note on the count: row 15 is primary (b). Rows 1, 2, 11 and 6 are primary (c). Every numeric claim I checked by hand (the U06 tables for w = 1, 0 and 2; the backward-pass values −2 and −1; the stamp list 7 to 0; the 13-Values stamp offset; the counting table ratios; the 64x, 132x, 11x and 15x timing ratios) is internally consistent, so the stuck points above concern provenance and missing definitions, not arithmetic.

## Comprehension answers

From the chapter alone. All five could be answered.

1. The column is the change in *L* divided by the change in *u*: the slope of the squaring stage on its own, with *u* treated as the knob. The chapter says it is "twice *u*, which is what U03's power rule gives for the slope of *u*² with respect to *u*". At *w* = 1, *u* = 4, so the value is 2 × 4 = 8, and the nudged ratios 8.3, 8.03, 8.003 close on it.

2. The multiply node hands *w* the value of *x* and hands *x* the value of *w*. So the local slopes are *x* for *w* and *w* for *x*. At the chapter's values (*w* = 1.5, *x* = 2) these are 2 for *w* and 1.5 for *x*.

3. The engine adds the two shares, giving 3 + 3 = 6. The chapter's reason: a nudge in *w* travels down every line leaving *w*, so both routes carry a separate effect of the same nudge, and the total effect is their sum. Adding the routes gives the true slope, 2*w* = 6 at *w* = 3. Passing on just one share would give 3, which the chapter shows is wrong.

4. A node's stamp is always larger than the stamps of the nodes it was built from, so every node that uses a given node has a larger stamp. Visiting largest first means every user of a node is visited, and has passed its share down, before the node itself. Its slope is then complete when it is used. Visiting in another order would pass on a partial slope, such as 3 instead of 6 in the *w*·*w* case.

5. Numerical slopes are faster at 1, 10 and 100 knobs because the engine has a fixed overhead: every node is a Python instance with five attributes and two lists. At 100 knobs one engine step is about 100 times a plain run, where the counting predicted about 5. At 1,000 knobs numerical slopes need one extra run per knob, so their cost grows as knobs times machine size, while the engine's cost grows only with the machine size. The chapter gives 993 ms against 159 ms.

## Exercise attempt (U06-E1)

Prediction, written before any computation: for (2*w* − 1)³ at *w* = 1, the guess is 6. Reason: the inner stage is *u* = 2*w* − 1, with slope 2, and at *u* = 1 the outer stage has slope 3*u*² = 3. The chapter's rule that rates multiply gives 2 × 3 = 6.

Chain-rule table (the fifth column is the power-rule derivation by hand: dL/dw = (du/dw) · (dL/du), with dL/du taken at the *u* the inner stage produced):

Numerical columns below come from a plain central-difference stand-in I ran in Python (step 1e-6). They are not `bench.check.numeric_slope`, which I did not run because it lives in the bench package and I was limited to the three named files.

| Function | *w* | du/dw | dL/du | product (chain rule) | dL/dw (numeric, whole function) |
|---|---|---|---|---|---|
| u = 2w − 1, L = u³ | −1 | 2 | 27 | 54 | 54 |
| u = 2w − 1, L = u³ | 0.5 | 2 | 0 | 0 | 0 |
| u = 2w − 1, L = u³ | 2 | 2 | 27 | 54 | 54 |
| u = w² + 1, L = u³ | −1 | −2 | 12 | −24 | −24 |
| u = w² + 1, L = u³ | 0.5 | 1 | 4.6875 | 4.6875 | 4.688 |
| u = w² + 1, L = u³ | 2 | 4 | 75 | 300 | 300 |
| u = 1 − 3w, L = u⁴ | −1 | −3 | 256 | −768 | −768 |
| u = 1 − 3w, L = u⁴ | 0.5 | −3 | −0.5 | 1.5 | 1.5 |
| u = 1 − 3w, L = u⁴ | 2 | −3 | −500 | 1500 | 1500 |

Derivations of the chain-rule column, for the record: for L = u³, dL/du = 3u²; for u = w² + 1, du/dw = 2w; for L = u⁴, dL/du = 4u³.

Pattern (step 3): the slope of the whole function at a point is the slope of the inner stage times the slope of the outer stage, measured at the value the inner stage produced.

Check at *w* = 1 for the first function: u = 1, du/dw = 2, dL/du = 3, product 6, matching the prediction.

Done-when test: every chain-rule value matches the stand-in numerical slope to three decimals at all nine pairs, with one caveat. For u = w² + 1 at w = 0.5 the exact value is 4.6875, which sits on a rounding boundary: the stand-in gives 4.687 at the chain-rule side and 4.688 at the whole-function side. The two are the same number in exact arithmetic.

Exercise status: partially completed. The analytic work and the prediction are complete. The `bench.check.numeric_slope` measurements were not taken, so the done-when test is checked against a stand-in only.

## Summary

Stuck points by category: (a) 3, (b) 2, (c) 4, (d) 3, (e) 2; total 14 (primary category per row, see note above).
Comprehension questions answered from the chapter alone: 5 of 5.
Exercise U06-E1: partially completed (chain rule and prediction done; bench numeric_slope not run, a stand-in used).
