"""E1: a scalar reverse-mode autodiff engine in pure Python (no NumPy),
used to train a two-layer MLP on a hand-made two-moons dataset."""
import math, random, sys, time

random.seed(0)


class Value:
    """A scalar that remembers how it was computed, so we can backprop."""
    def __init__(self, data, parents=(), backward=lambda: None):
        self.data, self.grad = data, 0.0
        self._parents, self._backward = parents, backward

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other))
        def backward():
            self.grad += out.grad
            other.grad += out.grad
        out._backward = backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other))
        def backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._backward = backward
        return out

    def tanh(self):
        t = math.tanh(self.data)
        out = Value(t, (self,))
        def backward():
            self.grad += (1 - t * t) * out.grad
        out._backward = backward
        return out

    def relu(self):
        out = Value(max(0.0, self.data), (self,))
        def backward():
            self.grad += (out.data > 0) * out.grad
        out._backward = backward
        return out

    def log_sigmoid_loss(self, label):
        """Binary cross-entropy on a logit: log(1 + exp(-y*z)), y in {-1,+1}."""
        z = label * self.data
        loss = math.log1p(math.exp(-z)) if z > -30 else -z
        out = Value(loss, (self,))
        def backward():
            self.grad += (-label / (1 + math.exp(min(z, 50)))) * out.grad
        out._backward = backward
        return out

    __radd__ = __add__
    __rmul__ = __mul__

    def backward(self):
        order, seen = [], set()
        def build(v):
            if id(v) not in seen:
                seen.add(id(v))
                for p in v._parents:
                    build(p)
                order.append(v)
        build(self)
        self.grad = 1.0
        for v in reversed(order):
            v._backward()


class Layer:
    def __init__(self, n_in, n_out, act):
        s = 1 / math.sqrt(n_in)
        self.w = [[Value(random.uniform(-s, s)) for _ in range(n_in)] for _ in range(n_out)]
        self.b = [Value(0.0) for _ in range(n_out)]
        self.act = act

    def __call__(self, x):
        outs = []
        for wrow, b in zip(self.w, self.b):
            z = b
            for wi, xi in zip(wrow, x):
                z = z + wi * xi
            outs.append(z.tanh() if self.act else z)
        return outs

    def params(self):
        return [w for row in self.w for w in row] + self.b


# two-layer MLP: 2 -> 16 (tanh) -> 1 logit
hidden = Layer(2, 16, act=True)
out = Layer(16, 1, act=False)
params = hidden.params() + out.params()
model = lambda x: out(hidden(x))[0]


def two_moons(n, noise=0.1):
    pts = []
    for i in range(n):
        t = math.pi * random.random()
        if i % 2 == 0:
            x, y, lab = math.cos(t), math.sin(t), 1
        else:
            x, y, lab = 1 - math.cos(t), 0.5 - math.sin(t), -1
        pts.append(([x + random.gauss(0, noise), y + random.gauss(0, noise)], lab))
    return pts


train, test = two_moons(200), two_moons(200)
accuracy = lambda data: sum((model(x).data > 0) == (lab > 0) for x, lab in data) / len(data)

t0 = time.time()
print(f"start: train acc {accuracy(train):.3f} test acc {accuracy(test):.3f}")
steps = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
lr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
for step in range(steps):
    batch = random.sample(train, 32)
    loss = sum(model(x).log_sigmoid_loss(lab) for x, lab in batch) * (1 / len(batch))
    for p in params:
        p.grad = 0.0
    loss.backward()
    lr_t = lr * (1 - 0.9 * step / steps)
    for p in params:
        p.data -= lr_t * p.grad
    if step % (steps // 10) == 0 or step == steps - 1:
        print(f"step {step:4d} loss {loss.data:.4f} train acc {accuracy(train):.3f}")
print(f"final: train acc {accuracy(train):.3f} test acc {accuracy(test):.3f} "
      f"params {len(params)} time {time.time()-t0:.1f}s")
