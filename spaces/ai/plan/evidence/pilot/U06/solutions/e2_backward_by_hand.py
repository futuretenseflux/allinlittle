"""U06-E2 Backward by hand -- reference solution (the paper work, written as code).
Deterministic; no seed needed. Counting rule: forward = one operation per node;
backward = one multiply and one add per arrow, plus one multiply for the local
slope 2*u of each square node; numerical = (knobs + 1) runs of the forward pass."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bench.check import numeric_slope

t0 = time.perf_counter()

# Part 1: L = (w*x + b - y)**2 with w = 0.5, b = -1, x = 4, y = 2
w, b, x, y = 0.5, -1.0, 4.0, 2.0
m = w * x          # multiply node
a = m + b          # add node
r = a - y          # subtract node
L = r ** 2         # square node
print("forward: m =", m, " a =", a, " r =", r, " L =", L)
gL = 1.0
gr = gL * (2 * r)      # square: local slope 2r
ga = gr * 1.0          # subtract: +1 to its left input
gy = gr * -1.0         # ... -1 to its right input
gm = ga * 1.0          # add: 1 to each input
gb = ga * 1.0
gw = gm * x            # multiply: each input gets the other's value
gx = gm * w
print("backward: dL/dr =", gr, " dL/da =", ga, " dL/dm =", gm, " dL/dw =", gw, " dL/db =", gb,
      " dL/dx =", gx, " dL/dy =", gy)
def Lw(t): return (t * x + b - y) ** 2
def Lb(t): return (w * x + t - y) ** 2
nw, nb = numeric_slope(Lw, w), numeric_slope(Lb, b)
print("numeric_slope: dL/dw =", round(nw, 6), " dL/db =", round(nb, 6))
assert abs(gw - nw) < 1e-6 and abs(gb - nb) < 1e-6
fwd1 = 4                    # mul, add, sub, square
bwd1 = 2 * (2 + 2 + 2 + 1) + 1
num1 = (2 + 1) * fwd1       # knobs w and b

# Part 2: L = w*w*x with w = 3, x = 2
w, x = 3.0, 2.0
m = w * w
L = m * x
print("forward: m =", m, " L =", L)
gL = 1.0
gm = gL * x            # L = m*x: m gets x
gx = gL * m            # x gets m
route1 = gm * w        # m = w*w: first input gets the second's value
route2 = gm * w        # second input gets the first's value
gw = route1 + route2   # both routes arrive at w: add
print("backward: dL/dm =", gm, " routes into w:", route1, route2, " dL/dw =", gw)
def Lw2(t): return t * t * x
nw2 = numeric_slope(Lw2, w)
print("numeric_slope: dL/dw =", round(nw2, 6))
assert abs(gw - nw2) < 1e-6
fwd2 = 2
bwd2 = 2 * (2 + 2)
num2 = (1 + 1) * fwd2

print("\n expression              forward  backward  backward/forward  numerical runs (ops)")
print(f" (w*x + b - y)**2        {fwd1:>7}  {bwd1:>8}  {bwd1/fwd1:>16.2f}  3 ({num1})")
print(f" w*w*x                   {fwd2:>7}  {bwd2:>8}  {bwd2/fwd2:>16.2f}  2 ({num2})")
print(f"done-when passed; wall-clock {time.perf_counter() - t0:.4f} s")
