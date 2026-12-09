---
title: Two knobs and many valleys
---

Give the machine a second knob, an offset $b$ that is added to every guess: $\hat y = w\cdot x + b$. The error is now a function of two numbers, $L(w,b)$, and its picture is a landscape over a plane, with $w$ one way along the ground, $b$ the other, and the error as height. To ask for a slope we must say in which direction. So hold $b$ still, and ask how fast $L$ changes as $w$ alone moves. That is the {term: partial derivative} with respect to $w$, written $\partial L/\partial w$, and it is found exactly as before, treating $b$ as a number that happens to be fixed: $\frac1N\sum 2(\hat y-y)\,x$. Hold $w$ still and move $b$ alone, and $b$ multiplies a 1 where $w$ multiplied $x$, so $\partial L/\partial b=\frac1N\sum 2(\hat y-y)$. The slope along $b$ is the average doubled error.

Descent takes one step on each knob, each against its own slope, both computed at the current point before either moves.

:::python
```python
xs = [1, 2, 3, 4]
ys = [2, 2, 5, 6]

def L(w, b):
    return sum((w * x + b - y) ** 2 for x, y in zip(xs, ys)) / len(xs)

def slope_w(w, b):
    return sum(2 * (w * x + b - y) * x for x, y in zip(xs, ys)) / len(xs)

def slope_b(w, b):
    return sum(2 * (w * x + b - y) for x, y in zip(xs, ys)) / len(xs)

print(slope_w(0, 0), round((L(0.0001, 0) - L(0, 0)) / 0.0001, 3))
print(slope_b(0, 0), round((L(0, 0.0001) - L(0, 0)) / 0.0001, 3))

w, b, eta = 0.0, 0.0, 0.05
for step in range(2000):
    dw, db = slope_w(w, b), slope_b(w, b)
    w, b = w - eta * dw, b - eta * db
    if step + 1 in (1, 2, 10, 100):
        print(step + 1, round(w, 3), round(b, 3), round(L(w, b), 3))
print(round(w, 3), round(b, 3), round(L(w, b), 3))
```
The two derived slopes are checked against quotients first.
:::

The checks agree: -22.5 against -22.499, and -7.5 against -7.5. The path then runs through $(1.125,\ 0.375)$ after one step, $(1.312,\ 0.431)$ after two, $(1.366,\ 0.393)$ after ten and $(1.466,\ 0.101)$ after a hundred, and ends at $(1.5,\ 0)$ with error 0.375. The offset first climbs, then returns to 0, because the table was made near a line through zero. On a map the path cuts across the valley and then slides along its floor.

:::figure
```fig
const xs = [1, 2, 3, 4], ys = [2, 2, 5, 6], N = 4;
const sw = (w, b) => xs.reduce((s, x, i) => s + 2 * (w * x + b - ys[i]) * x, 0) / N, sb = (w, b) => xs.reduce((s, x, i) => s + 2 * (w * x + b - ys[i]), 0) / N;
const X = w => 40 + w * 100, Y = b => 190 - b * 100;
const rings = [0.6, 1.5, 3, 5].map(level => {
  const pts = Array.from({ length: 73 }, (_, k) => { const t = k * Math.PI / 36, c = Math.cos(t), s = Math.sin(t), q = xs.reduce((a, x) => a + (c * x + s) ** 2, 0) / N, r = Math.sqrt((level - 0.375) / q); return [X(1.5 + r * c), Y(r * s)]; });
  return path('M' + pts.map(p => p.map(v => +v.toFixed(1)).join(' ')).join('L'), 'none s-ghost');
});
let w = 0, b = 0; const trail = [[X(0), Y(0)]];
for (let i = 0; i < 100; i++) { const dw = sw(w, b), db = sb(w, b); w -= 0.05 * dw; b -= 0.05 * db; trail.push([X(w), Y(b)]); }
return svg(400, 330, rings, path('M' + trail.map(p => p.map(v => +v.toFixed(1)).join(' ')).join('L'), 'none s-red thick'), circle(X(0), Y(0), 5, 'red'), circle(X(1.5), Y(0), 5, 'gold'),
  text(X(0) + 4, Y(0) + 20, 'start (0, 0)', { anchor: 'start' }), text(X(1.5) + 10, Y(0) + 20, 'bottom (1.5, 0)', { anchor: 'start' }));
```
Closed curves join points of equal error across $w$ (along) and $b$ (up). The {red: path} of a hundred steps ends at the {gold: bottom}.
:::

All this has run on bowls, and a bowl has one bottom. A function of a knob can have several. Take $f(w)=\sin(3w)+0.3w^2$, which has three valleys between $-3$ and $3$, and run descent on it from three starting points, with a slope found by the quotient since we have no formula.

:::python
```python
import math

def f(w):
    return math.sin(3 * w) + 0.3 * w * w

def slope(w, h=0.0001):
    return (f(w + h) - f(w)) / h

for start in [-2.0, 0.0, 2.0]:
    w = start
    for step in range(200):
        w = w - 0.02 * slope(w)
    print(start, round(w, 3), round(f(w), 3))
```
:::

The three runs end at $w=-2.448$ with $f=0.925$, at $-0.491$ with $-0.923$, and at $1.471$ with $-0.306$. Three starts, three valleys, and only one of them is the deepest. Descent stops where the slope is zero, and the slope is zero at the bottom of every valley, shallow or deep. It finds the valley under its feet and has no way to see another.

:::figure
```fig
const f = w => Math.sin(3 * w) + 0.3 * w * w, X = w => 20 + (w + 3) * 70, Y = v => 130 - v * 45;
const pts = Array.from({ length: 121 }, (_, i) => -3 + i * 0.05).map(w => [X(w), Y(f(w))]);
const col = ['red', 'blue', 'gold'];
return svg(440, 200, path('M' + pts.map(p => p.map(v => +v.toFixed(1)).join(' ')).join('L'), 'none s-ink thick'),
  [[-2, -2.448], [0, -0.491], [2, 1.471]].map(([a, z], i) => [circle(X(a), Y(f(a)) - 12, 5, col[i]), circle(X(z), Y(f(z)), 6, col[i])]));
```
Each small dot above the curve is a start, and the larger dot in the same color is where descent ends. The {blue: middle one} found the deepest valley and the others did not.
:::

Keep that picture; it will return. Two knobs needed two slopes written by hand. A thousand knobs need a thousand. The next chapter, Many knobs, builds a way to write all of them as a single object.

:::ledger
### Words
slope; derivative; $dL/dw$; partial derivative; learning rate; divergence; closed-form solution; numerical slope check; Key.

### The card
**Gradient descent.** Given: a function of the knobs whose slope can be computed. Shape: one setting of the knobs. Goal: the lowest value of that function. Finder: before use, repeat "step against the slope": subtract the learning rate times each knob's slope; at use, nothing. Evidence: with a small enough step the error falls at every step, shown exactly on a bowl, where the edge is $\eta=1/a$; no promise of the deepest valley. **Moved** (from trial and nudge): Finder, the direction is calculated and not tried.

### Key
Downhill. *Nudge every knob a little in the direction that lowers the error.* A ball on a curve, with an arrow for the slope.

### Kept
Trial and nudge costs two extra runs per knob per step. Descent on three starting points ends in three different valleys.

### Handed on
Many knobs builds the thousand slopes as one object. Chains finds the slopes of a machine without writing a formula for each.
:::
