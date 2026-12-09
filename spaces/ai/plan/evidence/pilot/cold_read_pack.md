# Cold-read pack for U06

## The reader
The reader knows arithmetic, algebra, functions and graphs, and writes Python with functions, conditionals, loops and lists (U01). They built the one-knob machine *ŷ* = *w*·*x* and its mean squared error (U02). They know the derivative as the number the difference quotient settles to, the power, sum and constant-multiple rules, partial derivatives, gradient descent, and `numeric_slope` for checking a slope (U03). They know vectors, the linear model *ŷ* = **w**·**x** + *b*, the gradient as a vector, and NumPy arrays (U04); matrices, least squares by the normal equations and by descent, and power features for fitting curves (U05). Every machine so far needed its slope derived by hand. They have not met the chain rule, have not written a Python class, and do not know that slopes can be computed automatically.

# Ledger slice for U06

Every term and symbol the reader has been taught before U06, with the unit that taught it. Anything not here, and not in U06's own `introduces` list, may not be used without being taught.


## P0 · The whole in a nutshell

Terms and symbols: notebook; cell; running a cell; machine; search; learning; knob; nudge; miss; the Five Questions; Given; Shape; Goal; Finder; Evidence; before use; at use; card; Moved; the Atlas; the Cast; the Maze; the Page; the Digits; the Scatter; the Sum; Book

Mathematics: 


## U01 · Numbers and names

Terms and symbols: Python; value; integer; decimal number (float); text (string); True and False; name (variable); assignment; expression; operator; // and %; **; function; def; return; argument; conditional (if and else); loop (for and while); range; list; index; len; append; error message; traceback; module; import; bench package; f(x) notation; x-axis and y-axis; test

Mathematics: negative numbers and the sign rules; fractions as division and their decimals; powers as repeated multiplication; place value as powers of ten; quotient and remainder; square root as undoing a square; variable; expression; function as a machine with an input and an output; graph of a function from a table of values; straight line as the graph of a multiply-then-add rule


## U02 · A machine with one knob

Terms and symbols: guess ŷ; hat notation; knob w; offset b; example; data table; x⁽ⁱ⁾ and y⁽ⁱ⁾; N; error; squared error; absolute error; Σ; mean squared error; L(w); error curve; trial and nudge; nudge size; evaluation count; matplotlib; plot; axis labels; seed

Mathematics: error as guess minus truth; squaring to remove sign; absolute value; the summation sign; mean; a function of the knob rather than of the input; a function of two numbers


## U03 · Downhill

Terms and symbols: slope; derivative; d/dw notation; partial derivative; ∂ notation; gradient descent; learning rate η; step; divergence; local minimum; closed-form solution; numerical slope check

Mathematics: slope of a line; derivative as the limit of a difference quotient; power rule; sum and constant-multiple rules; partial derivative; minimum where the slope is zero


## U04 · Many knobs

Terms and symbols: vector; bold x and w; component; xᵢ; dimension d; arrow; origin; length; distance; dot product; perpendicular; cosine; cosine similarity; linear model; ŷ = w·x + b; gradient; ∇L; NumPy; array; elementwise operation; vectorise; shape; image as a vector; pixel

Mathematics: vector as a list of numbers and as an arrow; vector addition and scaling; Pythagoras' theorem; length of a vector; distance between two points; dot product; perpendicular means dot product zero; cosine of an angle as a ratio in a right-angled triangle; angle between two vectors; gradient as the vector of partial derivatives


## U05 · Tables that transform

Terms and symbols: matrix; bold W and X; Wᵢⱼ; row; column; N × d; data table X; matrix–vector product; matrix–matrix product; transpose; ᵀ; identity matrix I; inverse; linear system; elimination; singular; column of ones; least squares; normal equations; made-up feature; polynomial features; degree; batch; X @ W.T; np.linalg.solve; multiplication count

Mathematics: matrix as a table of numbers; matrix as a machine that turns vectors into vectors; matrix–vector product; matrix–matrix product as one machine after another; shape rule for products; order of multiplication matters; transpose and the transpose of a product; identity matrix; inverse matrix; solving a system of linear equations by elimination; a matrix with no inverse; normal equations for least squares; polynomial as a sum of powers; counting multiplications in a product


## The Bench as it stands before U06

- bench package (U01)
- bench.arith.add_digits (U01)
- bench.arith.root_by_halving (U01)
- bench.onek.guess (U02)
- bench.onek.mse (U02)
- bench.onek.nudge_fit (U02)
- bench.onek.mse_wb (U02)
- bench.onek.nudge_fit_wb (U02)
- bench.scatter.line (provided generator) (U02)
- bench.descent.minimise (U03)
- bench.check.numeric_slope (U03)
- bench.vec.add (U04)
- bench.vec.scale (U04)
- bench.vec.dot (U04)
- bench.vec.norm (U04)
- bench.vec.dist (U04)
- bench.vec.cosine (U04)
- bench.linear.predict (U04)
- bench.linear.mse (U04)
- bench.linear.grad (U04)
- bench.linear.fit (U04)
- bench.data.digits (provided loader) (U04)
- bench.linear.predict_batch (U05)
- bench.linear.grad_batch (U05)
- bench.linear.lstsq (U05)
- bench.features.powers (U05)
- bench.cost.matmul_count (U05)


## Cards on the last page of U05 (the direct prerequisite)

**Least squares by the normal equations** — Given: a table of examples, each a list of inputs and one output. Shape: *ŷ* = **w**·**x** + *b*, with a column of ones holding *b*. Goal: the smallest mean squared error on the table. Finder: before use, one solve of **X**ᵀ**X** **w** = **X**ᵀ**y**; at use, one dot product. Evidence: it lands where the gradient is zero, and agrees with descent. **Moved** (from the linear model by gradient descent of U04): Finder, one solve replaces many steps.

**Linear fit on made-up features** — Given: a table with one input and one output. Shape: a sum of powers of *x* up to a chosen degree, each with its own knob. Goal: the smallest mean squared error on the table. Finder: before use, the normal equations; at use, compute the powers and one dot product. Evidence: the error on the same table, which only falls as the degree rises. **Moved** (from least squares by the normal equations): Shape, the inputs are made up from the old one; the method is unchanged.


# First exercise, as the reader sees it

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
