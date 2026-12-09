"""U06-E4 Retrain everything -- reference solution.
Seeds: data seeds 2 (U02), 3 (U03), 4 (U04), 5 (U05), 7 (timing). Run on one CPU core."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from bench.autodiff import Value
from bench.descent import train
from bench.scatter import line
from bench.linear import lstsq
from bench.features import powers

T0 = time.perf_counter()

def mse(yhats, ys):
    total = 0
    for i in range(len(ys)):
        total = total + (yhats[i] - ys[i]) ** 2
    return total / len(ys)

# U02: the one-knob machine yhat = w*x
xs2, ys2 = line(20, 2.0, 0.0, 0.1, seed=2)
def loss_onek(k):
    yhats = []
    for x in xs2:
        yhats.append(k[0] * x)
    return mse(yhats, ys2)
t = time.perf_counter()
(w,), L = train(loss_onek, [0.0], 0.5, 200)
closed = sum(x * y for x, y in zip(xs2, ys2)) / sum(x * x for x in xs2)
print(f"U02 one knob   engine w={w:.6f}            closed w={closed:.6f}            "
      f"final L={L[-1]:.6f}  {time.perf_counter()-t:.2f}s")
assert abs(w - closed) < 5e-4

# U03: the two-knob line yhat = w*x + b
xs3, ys3 = line(20, 1.5, 0.5, 0.2, seed=3)
def loss_line(k):
    yhats = []
    for x in xs3:
        yhats.append(k[0] * x + k[1])
    return mse(yhats, ys3)
t = time.perf_counter()
(w, b), L = train(loss_line, [0.0, 0.0], 0.5, 300)
cw, cb = lstsq(np.array(xs3)[:, None], ys3)
print(f"U03 line       engine w={w:.6f} b={b:.6f}  closed w={cw[0]:.6f} b={cb:.6f}  "
      f"final L={L[-1]:.6f}  {time.perf_counter()-t:.2f}s")
assert abs(w - cw[0]) < 5e-4 and abs(b - cb) < 5e-4

# U04: the linear model yhat = w.x + b with d = 3 inputs
rng = np.random.default_rng(4)
X4 = rng.uniform(-1, 1, (30, 3))                       # (N, d)
y4 = X4 @ np.array([1.0, -2.0, 0.5]) + 0.3 + 0.1 * rng.normal(size=30)
X4l = X4.tolist(); y4l = y4.tolist()
def loss_linear(k):
    yhats = []
    for row in X4l:
        yhats.append(k[0] * row[0] + k[1] * row[1] + k[2] * row[2] + k[3])
    return mse(yhats, y4l)
t = time.perf_counter()
k4, L = train(loss_linear, [0.0, 0.0, 0.0, 0.0], 0.5, 400)
cw, cb = lstsq(X4, y4)
print("U04 linear     engine", np.round(k4, 6), " closed", np.round(np.append(cw, cb), 6),
      f" final L={L[-1]:.6f}  {time.perf_counter()-t:.2f}s")
assert np.max(np.abs(np.array(k4) - np.append(cw, cb))) < 5e-4

# U05: the curve fitter, powers of x up to degree 3
rng = np.random.default_rng(5)
x5 = rng.uniform(-1, 1, 30)
y5 = 1.0 - 2.0 * x5 + 0.5 * x5 ** 3 + 0.1 * rng.normal(size=30)
P = powers(x5, 3)                                      # (N, 3)
Pl = P.tolist(); y5l = y5.tolist()
def loss_curve(k):
    yhats = []
    for row in Pl:
        yhats.append(k[0] * row[0] + k[1] * row[1] + k[2] * row[2] + k[3])
    return mse(yhats, y5l)
t = time.perf_counter()
k5, L = train(loss_curve, [0.0, 0.0, 0.0, 0.0], 0.5, 4000)
cw, cb = lstsq(P, y5)
print("U05 curve      engine", np.round(k5, 6), " closed", np.round(np.append(cw, cb), 6),
      f" final L={L[-1]:.6f}  {time.perf_counter()-t:.2f}s")
assert np.max(np.abs(np.array(k5) - np.append(cw, cb))) < 5e-4
print(f"retraining wall-clock {time.perf_counter()-T0:.2f} s")

# Timing: yhat = w.x (d knobs, no offset) on N = 20 examples; one slope step each way.
rng = np.random.default_rng(7)
N = 20
def plain_loss(ws, X, y):
    total = 0.0
    for i in range(N):
        s = 0.0
        for j in range(len(ws)):
            s += ws[j] * X[i][j]
        total += (s - y[i]) ** 2
    return total / N
def engine_loss(ws, X, y):
    total = 0
    for i in range(N):
        s = ws[0] * X[i][0]
        for j in range(1, len(ws)):
            s = s + ws[j] * X[i][j]
        total = total + (s - y[i]) ** 2
    return total / N
def numeric_step(ws, X, y, h=1e-7):   # one-sided: one extra run per knob
    base = plain_loss(ws, X, y)
    g = []
    for j in range(len(ws)):
        up = list(ws); up[j] += h
        g.append((plain_loss(up, X, y) - base) / h)
    return g
def engine_step(ws, X, y):
    vs = [Value(v) for v in ws]
    engine_loss(vs, X, y).backward()
    return [v.grad for v in vs]

print("\nknobs  plain run (ms)  numerical step (ms)  engine step (ms)  numerical/engine  max slope diff")
for d in [1, 10, 100, 1000]:   # 1000 added beyond the spec to show the crossing
    X = rng.uniform(-1, 1, (N, d)).tolist(); y = rng.uniform(-1, 1, N).tolist()
    ws = rng.uniform(-1, 1, d).tolist()
    reps = {1: 2000, 10: 200, 100: 10, 1000: 2}[d]
    t = time.perf_counter()
    for _ in range(reps): plain_loss(ws, X, y)
    tr = (time.perf_counter() - t) / reps * 1000
    t = time.perf_counter()
    for _ in range(reps): gn = numeric_step(ws, X, y)
    tn = (time.perf_counter() - t) / reps * 1000
    t = time.perf_counter()
    for _ in range(reps): ge = engine_step(ws, X, y)
    te = (time.perf_counter() - t) / reps * 1000
    diff = max(abs(a - b) for a, b in zip(gn, ge))
    print(f"{d:>5}  {tr:>14.3f}  {tn:>19.3f}  {te:>16.3f}  {tn/te:>16.2f}  {diff:.1e}")
print(f"total wall-clock {time.perf_counter()-T0:.2f} s")
