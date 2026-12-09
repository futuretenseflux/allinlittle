"""U06-E3 The engine -- reference tests: twenty expressions, then the planted bug.
Knob values drawn once with numpy seed 6 and printed, so the test is fixed."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from bench.autodiff import Value, gradient_check
import buggy_engine

t0 = time.perf_counter()

# Twenty expressions of a list of knobs k. "reuse" marks those that use some
# node along more than one route.
def e01(k): return k[0] + k[1]
def e02(k): return k[0] * k[1]
def e03(k): return k[0] - k[1]
def e04(k): return k[0] / k[1]
def e05(k): return k[0] ** 3
def e06(k): return 3 * k[0] + 2
def e07(k): return (k[0] * 2.5 + k[1] - 4.0) ** 2
def e08(k): return 1 / (k[0] ** 2 + 1)
def e09(k): return (2 * k[0] - 1) ** 3
def e10(k): return k[0] * k[1] - k[2] / 4
def e11(k): return k[0] * k[0]
def e12(k): return k[0] + k[0]
def e13(k): return k[0] * k[0] * k[0] - 2 * k[0]
def e14(k): return (k[0] + k[1]) * (k[0] - k[1])
def e15(k): return k[0] / (k[0] + k[1] ** 2)
def e16(k):
    a = k[0] * k[1]
    return a * a + a
def e17(k):
    t = k[0] - 1
    return (t ** 2 + t) ** 2
def e18(k):
    total = 0
    for i in range(3):
        total = total + (k[0] * i + k[1] - (2 * i + 1)) ** 2
    return total / 3
def e19(k): return (k[0] * k[1] + k[2]) ** 2 / (k[0] ** 2 + 1)
def e20(k): return k[0] ** 0.5 * k[1] - k[2] ** -2

tests = [(e01, 2, False), (e02, 2, False), (e03, 2, False), (e04, 2, False),
         (e05, 1, False), (e06, 1, False), (e07, 2, False), (e08, 1, False),
         (e09, 1, False), (e10, 3, False), (e11, 1, True), (e12, 1, True),
         (e13, 1, True), (e14, 2, True), (e15, 2, True), (e16, 2, True),
         (e17, 1, True), (e18, 2, True), (e19, 3, True), (e20, 3, False)]

rng = np.random.default_rng(6)
knob_sets = []
for f, n, reuse in tests:
    knob_sets.append([float(round(v, 3)) for v in rng.uniform(0.5, 2.0, n)])

print(" test  reuse  correct engine   buggy engine   largest |engine - numeric|")
n_pass = 0; n_caught = 0
for idx in range(len(tests)):
    f, n, reuse = tests[idx]
    knobs = knob_sets[idx]
    ok, eng, num = gradient_check(f, knobs)
    bug_ok, beng, bnum = buggy_engine.gradient_check(f, knobs)
    gap = max(abs(eng[i] - num[i]) for i in range(n))
    n_pass += ok
    n_caught += (not bug_ok)
    print(f"  e{idx+1:02d}  {'yes' if reuse else 'no ':<5}  {'pass' if ok else 'FAIL':<14} "
          f"{'pass' if bug_ok else 'FAIL (caught)':<14} {gap:.1e}   knobs={knobs}")
print(f"correct engine passes {n_pass}/20; buggy engine caught by {n_caught}/20")
caught = [idx + 1 for idx in range(20) if not buggy_engine.gradient_check(tests[idx][0], knob_sets[idx])[0]]
reused = [idx + 1 for idx in range(20) if tests[idx][2]]
print("caught:", caught)
print("reuse :", reused)

# smallest exposing expression
w = buggy_engine.Value(3.0); s = w * w; s.backward()
print("buggy engine slope of w*w at 3:", w.grad, "(true 6)")
w = buggy_engine.Value(3.0); s = w + w; s.backward()
print("buggy engine slope of w+w at 3:", w.grad, "(true 2)")

assert n_pass == 20
assert caught == reused
print(f"done-when passed; wall-clock {time.perf_counter() - t0:.4f} s")
