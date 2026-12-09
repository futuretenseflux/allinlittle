"""bench.descent -- minimise is a MINIMAL STAND-IN for U03; train is U06's addition."""
from bench.autodiff import Value
from bench.check import numeric_slope


def minimise(f, w, lr, steps):
    """U03 stand-in: one-knob gradient descent using numerical slopes."""
    for step in range(steps):
        w = w - lr * numeric_slope(f, w)
    return w


def train(loss_fn, knobs, lr, steps):
    """Gradient descent on any number of knobs, slopes from the engine.

    loss_fn takes a list of Values and returns one Value.
    knobs is a list of starting numbers. Returns (final knobs, losses).
    """
    ws = []
    for k in knobs:
        ws.append(Value(k))
    losses = []
    for step in range(steps):
        L = loss_fn(ws)
        L.backward()
        for w in ws:
            w.data -= lr * w.grad
        losses.append(L.data)
    final = []
    for w in ws:
        final.append(w.data)
    return final, losses
