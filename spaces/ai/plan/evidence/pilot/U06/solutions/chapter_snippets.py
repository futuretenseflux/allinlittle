"""Runs every code block shown in chapter.md, in order, in one fresh process.
Each block's printed output is copied into the chapter from runs/chapter_snippets.txt."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bench.autodiff import Value, backward_order, gradient_check
from bench.descent import train
from bench.scatter import line

print("-- block A: making Values")
w = Value(1.5)
b = Value(0.5)
print(w.data, w.grad, w.parents, w.stamp)
print(b.data, b.grad, b.parents, b.stamp)
print(Value.made)

print("-- block B: one multiply")
m = w * 2.0
print(m)
print(m.parents)
print(m.local, m.stamp)

print("-- block F: plain numbers on the left")
w = Value(2.0)
print(1 - w, 3 / w, 2 * w + 1)

print("-- block C: a set")
seen = set()
seen.add(w)
seen.add(b)
seen.add(w)
print(len(seen), w in seen, m in seen)

print("-- block D: the full example")
w, b = Value(1.5), Value(0.5)
L = (w * 2.0 + b - 4.0) ** 2
print(L)
for node in backward_order(L):
    print(node.stamp, node.data, len(node.parents))

print("-- block E: backward")
L.backward()
print(w.grad, b.grad)
L.backward()
print(w.grad, b.grad)

print("-- block G: gradient check")
def shared(k):
    a = k[0] * k[1]
    return a * a + a
print(gradient_check(shared, [1.639, 1.31]))

print("-- block H: train the one-knob machine")
xs, ys = line(20, 2.0, 0.0, 0.1, seed=2)
def loss_onek(k):
    total = 0
    for i in range(len(xs)):
        total = total + (k[0] * xs[i] - ys[i]) ** 2
    return total / len(xs)
knobs, losses = train(loss_onek, [0.0], 0.5, 200)
print(knobs, losses[0], losses[-1])
