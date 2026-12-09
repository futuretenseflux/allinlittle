"""Instrument (text version): step a calculation graph node by node, forward then
backward, with two routes meeting at a reused knob. Runs offline.
Graph: L = (w*w + b) * x  at w = 3, b = 1, x = 2.   Press Enter to step."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bench.autodiff import Value, backward_order

auto = "--auto" in sys.argv
w, b, x = Value(3.0), Value(1.0), Value(2.0)
names = {w: "w", b: "b", x: "x"}
m = w * w; names[m] = "m = w*w"
a = m + b; names[a] = "a = m + b"
L = a * x; names[L] = "L = a*x"

def show(note):
    print(note)
    for n in [w, b, x, m, a, L]:
        print(f"   {names[n]:<10} value {n.data:>6g}   slope {n.grad:>6g}")
    if not auto:
        input("   (Enter)")

print("FORWARD: values were filled as each node was made, in stamp order.")
show("after the forward pass")
order = backward_order(L)
for n in order:
    n.grad = 0.0
L.grad = 1.0
show("backward starts: slope 1 at L")
for n in order:
    for i in range(len(n.parents)):
        p = n.parents[i]
        before = p.grad
        p.grad += n.local[i] * n.grad
        print(f"   {names[n]} hands {n.local[i]:g} x {n.grad:g} = {n.local[i]*n.grad:g} "
              f"to {names[p]} ({before:g} -> {p.grad:g})")
    if n.parents:
        show(f"after visiting {names[n]}")
print("w received two shares, 6 and 6: its slope is 12 = 2*w*x.")
