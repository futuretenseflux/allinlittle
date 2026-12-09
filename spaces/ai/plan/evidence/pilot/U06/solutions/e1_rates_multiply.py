"""U06-E1 Rates multiply -- reference solution. Deterministic; no seed needed."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bench.check import numeric_slope

t0 = time.perf_counter()

# Three two-stage functions: inner u(w), outer L(u), and their slopes by rule.
def u1(w): return 2 * w - 1
def L1(u): return u ** 3
def du1(w): return 2.0
def dL1(u): return 3 * u ** 2

def u2(w): return w ** 2 + 1
def L2(u): return u ** 3
def du2(w): return 2 * w
def dL2(u): return 3 * u ** 2

def u3(w): return 1 - 3 * w
def L3(u): return u ** 4
def du3(w): return -3.0
def dL3(u): return 4 * u ** 3

def f1(w): return L1(u1(w))
def f2(w): return L2(u2(w))
def f3(w): return L3(u3(w))

cases = [("(2w - 1)**3", u1, L1, du1, dL1, f1),
         ("(w**2 + 1)**3", u2, L2, du2, dL2, f2),
         ("(1 - 3w)**4", u3, L3, du3, dL3, f3)]
points = [-1.0, 0.5, 2.0]

all_ok = True
for name, u, L, du, dL, f in cases:
    print(name)
    print("     w   du/dw (num)  dL/du (num)   product   dL/dw (num)   chain rule")
    for w in points:
        su = numeric_slope(u, w)
        sL = numeric_slope(L, u(w))
        s = numeric_slope(f, w)
        rule = dL(u(w)) * du(w)
        ok = abs(rule - s) < 0.0005  # three decimals
        all_ok = all_ok and ok
        print(f"  {w:>4}  {su:>10.4f}  {sL:>11.4f}  {su*sL:>10.4f}  {s:>11.4f}  {rule:>10.4f}  {'ok' if ok else 'MISMATCH'}")

# done-when
assert all_ok
print("prediction check: slope of (2w-1)**3 at w=1 by rule =", dL1(u1(1.0)) * du1(1.0),
      " numeric =", round(numeric_slope(f1, 1.0), 6))
print(f"done-when passed; wall-clock {time.perf_counter() - t0:.4f} s")
