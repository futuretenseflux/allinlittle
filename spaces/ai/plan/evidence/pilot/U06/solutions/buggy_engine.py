"""The provided engine for U06-E3. One line is wrong. A scalar reverse-mode automatic differentiation engine (U06).

Every Value remembers its number (data), the slope of the final error with
respect to it (grad), the Values it was made from (parents), the local slope
of this step with respect to each parent (local), and the order in which it
was made (stamp).
"""


class Value:
    made = 0  # how many Values exist so far; each new one takes the next stamp

    def __init__(self, data, parents=[], local=[]):
        self.data = float(data)
        self.grad = 0.0
        self.parents = parents  # never changed after this line
        self.local = local
        self.stamp = Value.made
        Value.made += 1

    def __repr__(self):
        return f"Value(data={self.data:.6g}, grad={self.grad:.6g})"

    # ---- the forward pass: each operation makes one new node ----------
    def __add__(self, other):
        other = as_value(other)
        return Value(self.data + other.data, [self, other], [1.0, 1.0])

    def __sub__(self, other):
        other = as_value(other)
        return Value(self.data - other.data, [self, other], [1.0, -1.0])

    def __mul__(self, other):
        other = as_value(other)
        return Value(self.data * other.data, [self, other], [other.data, self.data])

    def __truediv__(self, other):
        other = as_value(other)
        return Value(self.data / other.data, [self, other],
                     [1.0 / other.data, -self.data / other.data ** 2])

    def __pow__(self, n):  # n is a fixed plain number, not a Value
        return Value(self.data ** n, [self], [n * self.data ** (n - 1)])

    def __neg__(self):
        return Value(-self.data, [self], [-1.0])

    # ---- a plain number on the left: 2 + w, 2 - w, 2 * w, 2 / w --------
    def __radd__(self, other):
        return as_value(other) + self

    def __rsub__(self, other):
        return as_value(other) - self

    def __rmul__(self, other):
        return as_value(other) * self

    def __rtruediv__(self, other):
        return as_value(other) / self

    # ---- the backward pass ---------------------------------------------
    def backward(self):
        order = backward_order(self)
        for node in order:
            node.grad = 0.0
        self.grad = 1.0
        for node in order:
            for i in range(len(node.parents)):
                node.parents[i].grad = node.local[i] * node.grad


def as_value(x):
    if isinstance(x, Value):
        return x
    return Value(x)


def stamp_of(node):
    return node.stamp


def backward_order(L):
    """Every node L was built from, each once, latest-made first."""
    found = [L]
    seen = set()
    seen.add(L)
    i = 0
    while i < len(found):
        for p in found[i].parents:
            if p not in seen:
                seen.add(p)
                found.append(p)
        i += 1
    return sorted(found, key=stamp_of, reverse=True)


def gradient_check(expr, knobs, h=1e-6, tol=1e-6):
    """Compare engine slopes of expr at knobs with numerical slopes.

    expr takes a list of numbers (plain or Value) and returns one number.
    knobs is a list of plain numbers. Returns (passed, engine, numeric).
    Numerical slope of knob i: (expr(knobs, knob i moved +h) -
    expr(knobs, knob i moved -h)) / (2h), the formula of numeric_slope.
    """
    ws = []
    for k in knobs:
        ws.append(Value(k))
    expr(ws).backward()
    engine = []
    for w in ws:
        engine.append(w.grad)
    numeric = []
    for i in range(len(knobs)):
        up = []
        down = []
        for j in range(len(knobs)):
            if j == i:
                up.append(knobs[j] + h)
                down.append(knobs[j] - h)
            else:
                up.append(knobs[j])
                down.append(knobs[j])
        numeric.append((expr(up) - expr(down)) / (2 * h))
    passed = True
    for i in range(len(knobs)):
        if abs(engine[i] - numeric[i]) > tol * max(1.0, abs(numeric[i])):
            passed = False
    return passed, engine, numeric
