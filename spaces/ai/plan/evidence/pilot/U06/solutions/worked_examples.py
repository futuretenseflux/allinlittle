"""Every worked example the U06 narrative quotes. No randomness; seed not used."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bench.autodiff import Value, backward_order
from bench.check import numeric_slope

t0 = time.perf_counter()

print("== Beat 2: u = 3w + 1, L = u**2 ==")
for w in [1.0, 0.0, 2.0]:
    u = 3 * w + 1
    L = u ** 2
    print(f"w = {w}: u = {u}, L = {L}")
    for h in [0.1, 0.01, 0.001]:
        du = (3 * (w + h) + 1) - u
        dL = (3 * (w + h) + 1) ** 2 - L
        print(f"  h={h:<6} change in u={du:.6f}  du/h={du/h:.4f}  change in L={dL:.6f}"
              f"  dL/du={dL/du:.4f}  dL/h={dL/h:.4f}")

print("\n== Beat 3: (w*x - y)**2 with x = 2, y = 3, at w = 1 ==")
x, y, w = 2.0, 3.0, 1.0
r = w * x - y
print("r =", r, " chain rule 2*r*x =", 2 * r * x)
print("expanded U03 form 2*w*x**2 - 2*x*y =", 2 * w * x ** 2 - 2 * x * y)
def err(w):
    return (w * x - y) ** 2
print("numeric_slope =", round(numeric_slope(err, 1.0), 6))

print("\n== Beat 5: L = (w*x + b - y)**2, w=1.5, b=0.5, x=2, y=4 ==")
w, b, x, y = Value(1.5), Value(0.5), Value(2.0), Value(4.0)
m = w * x; a = m + b; r = a - y; L = r ** 2
for name, v in [("m", m), ("a", a), ("r", r), ("L", L)]:
    print(f"  forward {name} = {v.data}")
L.backward()
for name, v in [("L", L), ("r", r), ("a", a), ("m", m), ("b", b), ("w", w), ("x", x), ("y", y)]:
    print(f"  backward dL/d{name} = {v.grad}")
def Lw(t): return (t * 2.0 + 0.5 - 4.0) ** 2
def Lb(t): return (1.5 * 2.0 + t - 4.0) ** 2
print("  numeric dL/dw =", round(numeric_slope(Lw, 1.5), 6), " numeric dL/db =", round(numeric_slope(Lb, 0.5), 6))

print("\n== Beat 6: w*w at w = 3 ==")
w = Value(3.0); s = w * w
print("  local slopes handed back along the two routes:", s.local)
s.backward()
print("  engine slope of w*w:", w.grad, " numeric:", round(numeric_slope(lambda t: t * t, 3.0), 6))
print("  product rule: f = w+1, g = 2w-1 at w = 2")
w = Value(2.0); f = w + 1; g = 2 * w - 1; P = f * g; P.backward()
print("  engine:", w.grad, " f'g + fg' =", 1 * 3.0 + 3.0 * 2,
      " numeric:", round(numeric_slope(lambda t: (t + 1) * (2 * t - 1), 2.0), 6))

print("\n== Beat 7: stamps and order for L = (w*x + b - y)**2 ==")
w, b, x, y = Value(1.5), Value(0.5), Value(2.0), Value(4.0)
base = w.stamp
m = w * x; a = m + b; r = a - y; L = r ** 2
names = {w: "w", b: "b", x: "x", y: "y", m: "m", a: "a", r: "r", L: "L"}
print("  backward order:", [(names[n], n.stamp - base) for n in backward_order(L)])

print("\n== Beat 7: operation counts, model yhat = sum_j w_j*x_j, L = (yhat - y)**2, one example ==")
print("  knobs  forward  backward  numerical(one-sided: (knobs+1) runs)  ratio bwd/fwd")
counts = []
for d in [1, 2, 10, 100, 1000]:
    ws = [Value(0.1 * (j + 1)) for j in range(d)]
    xs = [0.5 + 0.01 * j for j in range(d)]
    yhat = ws[0] * xs[0]
    for j in range(1, d):
        yhat = yhat + ws[j] * xs[j]
    L = (yhat - 1.0) ** 2
    order = backward_order(L)
    fwd = 0; arrows = 0; squares = 0
    for n in order:
        if len(n.parents) > 0:
            fwd += 1
        arrows += len(n.parents)
        if len(n.parents) == 1:
            squares += 1
    bwd = 2 * arrows + squares
    num = (d + 1) * fwd
    counts.append((d, fwd, bwd, num))
    print(f"  {d:>5}  {fwd:>7}  {bwd:>8}  {num:>10}  {bwd/fwd:.2f}")

print(f"\nwall-clock {time.perf_counter() - t0:.3f} s")
