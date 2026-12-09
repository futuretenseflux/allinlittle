# U06 exercises

Every exercise starts with a written prediction. Write it down before you run anything, with one sentence saying why. Every exercise ends with a done-when test you can check yourself. All four are `cpu-laptop`.

---

## U06-E1 Rates multiply (45 minutes, cpu-laptop)

**Predict first.** Without a computer, guess the slope of (2*w* − 1)³ at *w* = 1. Write down your guess and how you got it.

1. Take these three two-stage functions. For each, the inner stage makes *u* from *w*, and the outer stage makes *L* from *u*.
   - *u* = 2*w* − 1, *L* = *u*³
   - *u* = *w*² + 1, *L* = *u*³
   - *u* = 1 − 3*w*, *L* = *u*⁴
2. For each function and each of the points *w* = −1, 0.5 and 2, use `bench.check.numeric_slope` to measure three slopes: d*u*/d*w* (slope of the inner stage alone at *w*), d*L*/d*u* (slope of the outer stage alone, measured at the *u* the inner stage produced), and d*L*/d*w* (slope of the whole function). Put them in a table with a fourth column holding the product of the first two.
3. Look at the table and write down the pattern in one sentence.
4. Now derive d*L*/d*w* for all three functions by the chain rule, using the power rule for each stage, and add it as a fifth column.
5. Check your prediction from the start against the first function's row at *w* = 1 (compute it).

Starter:

```python
from bench.check import numeric_slope

def u1(w): return 2 * w - 1
def L1(u): return u ** 3
def f1(w): return L1(u1(w))

print(numeric_slope(u1, 0.5), numeric_slope(L1, u1(0.5)), numeric_slope(f1, 0.5))
```

**Done when** every chain-rule slope in your fifth column matches the numerical slope of the whole function to three decimals, at all nine (function, point) pairs.

---

## U06-E2 Backward by hand (45 minutes, cpu-laptop; paper first)

**Predict first.** For the first calculation below, how many times the forward pass's operation count will the backward pass's count be? Write a number.

Counting rule: one operation for every add, subtract, multiply or power. Forward pass: one per node. Backward pass: for every link between a node and one of its inputs, one multiplication (slope from above times local slope) and one addition (into the input's slope); plus one multiplication for the local slope 2*r* of each square node.

1. On paper, draw the calculation graph of *L* = (*w*·*x* + *b* − *y*)² with nodes *m* = *w*·*x*, *a* = *m* + *b*, *r* = *a* − *y*, *L* = *r*².
2. With *w* = 0.5, *b* = −1, *x* = 4, *y* = 2, run the forward pass: write each node's value.
3. Run the backward pass: write slope 1 at *L*, then each node's slope, down to ∂*L*/∂*w* and ∂*L*/∂*b*.
4. Draw *L* = *w*·*w*·*x* as two multiply nodes (*m* = *w*·*w*, then *L* = *m*·*x*). With *w* = 3, *x* = 2, run forward and backward by hand. Write down both shares that arrive at *w* and what you do with them.
5. For both calculations, count forward operations, backward operations, and the number of runs numerical slopes would need (one plus one per knob: the knobs are *w*, *b* in the first and *w* in the second).
6. Check your two hand slopes for the first calculation, and your one for the second, with `numeric_slope`.

**Done when** all three hand slopes match `numeric_slope` (to six decimals), and your counts sit in a short table: expression, forward count, backward count, ratio, numerical runs.

---

## U06-E3 The engine (100 minutes, cpu-laptop)

**Predict first.** Part B gives you an engine with one wrong line. Before you look at it: of twenty tests, how many do you expect a single wrong line in the backward pass to fail? Write a number and a reason.

**Part A.** In `bench/autodiff.py`, write:

1. `class Value` storing `data`, `grad`, `parents`, `local` and `stamp`, with a class counter handing out stamps.
2. Special methods for `+`, `-`, `*`, `/`, unary `-`, and `**` with a fixed plain-number power; and the reflected versions so that `2 * w`, `1 - w`, `2 + w` and `3 / w` work. A helper `as_value(x)` wraps plain numbers.
3. `backward_order(L)`: every node `L` depends on, each once (use a set), latest stamp first.
4. `Value.backward()`: set every slope in the order to zero, set the error's slope to 1, then pass shares back with `+=`.
5. `gradient_check(expr, knobs, h=1e-6, tol=1e-6)`: `expr` takes a list of numbers and returns one number; `knobs` is a list of plain numbers. Return `passed, engine, numeric`, where `numeric[i]` is (expr with knob *i* raised by *h* − expr with knob *i* lowered by *h*) / 2*h*, and `passed` is `True` when every `abs(engine[i] - numeric[i]) <= tol * max(1, abs(numeric[i]))`.

Run your engine on the twenty provided expressions (knob values are given beside each; they were drawn once with seed 6):

| # | expression of knobs `k` | knobs |
|---|---|---|
| 1 | `k[0] + k[1]` | 1.307, 1.015 |
| 2 | `k[0] * k[1]` | 1.054, 1.062 |
| 3 | `k[0] - k[1]` | 1.981, 1.449 |
| 4 | `k[0] / k[1]` | 1.511, 0.995 |
| 5 | `k[0] ** 3` | 1.52 |
| 6 | `3 * k[0] + 2` | 0.684 |
| 7 | `(k[0] * 2.5 + k[1] - 4.0) ** 2` | 0.578, 1.775 |
| 8 | `1 / (k[0] ** 2 + 1)` | 0.513 |
| 9 | `(2 * k[0] - 1) ** 3` | 1.968 |
| 10 | `k[0] * k[1] - k[2] / 4` | 1.741, 1.678, 0.572 |
| 11 | `k[0] * k[0]` | 0.811 |
| 12 | `k[0] + k[0]` | 1.775 |
| 13 | `k[0] * k[0] * k[0] - 2 * k[0]` | 1.149 |
| 14 | `(k[0] + k[1]) * (k[0] - k[1])` | 1.441, 0.683 |
| 15 | `k[0] / (k[0] + k[1] ** 2)` | 0.78, 1.246 |
| 16 | `a = k[0] * k[1]`, then `a * a + a` | 1.639, 1.31 |
| 17 | `t = k[0] - 1`, then `(t ** 2 + t) ** 2` | 0.66 |
| 18 | mean over *i* = 0, 1, 2 of `(k[0] * i + k[1] - (2 * i + 1)) ** 2` | 1.799, 0.709 |
| 19 | `(k[0] * k[1] + k[2]) ** 2 / (k[0] ** 2 + 1)` | 1.159, 1.38, 0.979 |
| 20 | `k[0] ** 0.5 * k[1] - k[2] ** -2` | 1.127, 1.83, 1.181 |

**Part B.** The file `buggy_engine.py` is a complete engine with one wrong line. Run all twenty expressions through its `gradient_check`. Find the wrong line using only what the failing tests tell you. Then write two or three sentences: which tests fail, what they have in common that the passing ones lack, and the smallest expression that exposes the bug.

**Done when** your engine passes all twenty expressions to six decimals (`passed` is `True` for every one), and you have named the wrong line and explained why only some tests catch it.

---

## U06-E4 Retrain everything (80 minutes, cpu-laptop)

**Predict first.** For a linear model with 1, 10 and 100 knobs on twenty examples, how will the time for one slope step grow (a) with numerical slopes, one extra run per knob, and (b) with one forward and one backward pass through your engine? Write the factor you expect from 10 knobs to 100 for each, and which of the two you expect to be faster at 1 knob.

1. In `bench/descent.py`, write `train(loss_fn, knobs, lr, steps)`. `loss_fn` takes a list of `Value` knobs and returns the error as a `Value`; `knobs` is a list of starting numbers. Each step: build the error, run `backward()`, move every knob by `-lr * grad`. Return the final knobs (plain numbers) and the list of errors.
2. Refit, with no slope derived by hand, and compare with each machine's closed form:
   - the one-knob machine of U02, *ŷ* = *w*·*x*, on `line(20, 2.0, 0.0, 0.1, seed=2)`; closed form Σ *x*⁽ⁱ⁾*y*⁽ⁱ⁾ / Σ (*x*⁽ⁱ⁾)²;
   - the two-knob line of U03, *ŷ* = *w*·*x* + *b*, on `line(20, 1.5, 0.5, 0.2, seed=3)`; closed form `bench.linear.lstsq`;
   - the linear model of U04 with three inputs and an offset, on the table below (seed 4); closed form `lstsq`;
   - the curve fitter of U05, powers of *x* up to degree 3 from `bench.features.powers`, on the table below (seed 5); closed form `lstsq` on the powers.

   ```python
   rng = np.random.default_rng(4)
   X4 = rng.uniform(-1, 1, (30, 3))                       # (N, d)
   y4 = X4 @ np.array([1.0, -2.0, 0.5]) + 0.3 + 0.1 * rng.normal(size=30)
   rng = np.random.default_rng(5)
   x5 = rng.uniform(-1, 1, 30)
   y5 = 1.0 - 2.0 * x5 + 0.5 * x5 ** 3 + 0.1 * rng.normal(size=30)
   ```
   Turn the arrays into lists (`X4.tolist()`) before building the error from `Value` knobs.
   Use learning rate 0.5. Choose the number of steps yourself; record it.
3. Time one slope step for the model *ŷ* = **w**·**x** (no offset) with *d* = 1, 10 and 100 knobs on twenty examples: numerical slopes with the error written in plain numbers (one-sided, one extra run per knob) against your engine. Repeat each measurement enough times to get a stable average, on one CPU core. Optionally add *d* = 1,000.

**Done when** every refitted knob matches its closed form to three decimals, and your timing table shows the numerical time growing with the number of knobs (about a hundredfold per tenfold increase in knobs, at the larger sizes) while the engine's time grows only in proportion to the size of the calculation (about tenfold per tenfold).
