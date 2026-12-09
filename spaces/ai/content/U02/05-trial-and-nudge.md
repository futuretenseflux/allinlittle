---
title: Trial and nudge
---

The last problem stopped at $w=2$ and the bottom was at 2.07. A step of 0.5 could not see the difference, because from 2 both neighbors, 2.5 and 1.5, are worse. A smaller step would have gone on. This is the situation of the machine in *The whole in a nutshell*, which was given a knob, a nudge, and the rule of trying a little more and a little less and keeping the better. Now we write it ourselves, with the shrinking step the problem asked for.

The step is the {term: nudge size}, and we call it $\delta$. When neither neighbor beats the current knob, the nudge was too big for the place we are in, so we halve it. That is how `root_by_halving` closed in on a square root: when its gap overshot, it halved the gap. We stop when $\delta$ falls under a tolerance we choose.

:::move "halve the nudge"
*When neither neighbor is better, halve the step.* Reach for it with any search that moves by a fixed step: a big step travels fast and cannot settle, a small one settles and takes forever to arrive, and halving gives both in turn.
:::

Each pass asks for the loss at two knobs, so the cost of a fit is the number of times `mse` is called. The code counts that with a global tally that `mse` adds one to each time it runs.

:::python
```python
from random import Random

def scatter(seed):
    rng = Random(seed)
    xs = [i - 9.5 for i in range(20)]
    ys = [round(2 * x + rng.uniform(-3, 3), 1) for x in xs]
    return xs, ys

calls = 0
def mse(w, xs, ys):
    global calls
    calls += 1
    return sum((w * x - y) ** 2 for x, y in zip(xs, ys)) / len(xs)
```
The loss again, now counting how often it is asked for.
:::

The finder is a loop around it.

:::python
```python
def nudge_fit(xs, ys, w, delta, tol):
    best = mse(w, xs, ys)
    while delta > tol:
        up, down = mse(w + delta, xs, ys), mse(w - delta, xs, ys)
        if up < best:
            w, best = w + delta, up
        elif down < best:
            w, best = w - delta, down
        else:
            delta = delta / 2
    return w, best
```
The one-knob machine's finder. Its loop stops when the nudge size falls under `tol`.
:::

Three runs from $w=0$ with different starting nudges show what the size of $\delta$ costs.

:::python
```python
xs, ys = scatter(3)
for delta in (0.01, 0.1, 1):
    calls = 0
    w, best = nudge_fit(xs, ys, 0, delta, 0.001)
    print(delta, round(w, 3), round(best, 3), calls)
```
Starting nudge, the knob it ends on, the loss there, and the number of calls to `mse`.
:::

All three land at the bottom of the bowl, to within a thousandth: $w$ is 2.096 or 2.095 and the loss is 2.37. They differ in cost. A nudge of 0.01 needs 433 calls, because it crawls across the 2.1 units from 0 in steps that small. A nudge of 0.1 needs 63. A nudge of 1 needs 33, since it reaches 2 in two moves and spends the rest of its calls halving. No starting size is wrong, but a sensible one is about the size of the distance you expect to travel.

The machine is built, and it finds the bottom that the plot showed. One thing about it is still untested. Every line of the form $\hat y = w\cdot x$ passes through the point where $x$ and $\hat y$ are both zero, and every table so far lay near such a line. What happens when a table does not?

:::try P5 answer="2.44 | 2.442" ask="What loss does nudge_fit end on?"
**Find the crime.** A second table, made the same way, lies near a line that is not through zero. Run `nudge_fit` on it from $w=0$ with $\delta=1$ and a tolerance of 0.001. Read off the knob and the loss it reaches. Then try $w=1.5$ and $w=3$ by hand in `mse`. Can any knob bring the loss under 1? Say why, using the picture of what $\hat y=w\cdot x$ can draw.

:::python
```python
from random import Random

def scatter2(seed):
    rng = Random(seed)
    xs = [(i + 1) / 2 for i in range(20)]
    ys = [round(1.5 * x + 3 + rng.uniform(-1, 1), 1) for x in xs]
    return xs, ys

xs2, ys2 = scatter2(1)
print(xs2[0], ys2[0])
```
A table with inputs from 0.5 to 10.
:::

:::hint
The first row has input 0.5 and output 3.0. What does every guess $w\cdot 0.5$ look like, as $w$ changes, next to 3.0?
:::
:::hint
Every guess line passes through the point where $x=0$ and $\hat y=0$. Where do these points lie, at the left end?
:::
:::hint
Run `nudge_fit(xs2, ys2, 0, 1, 0.001)` and then `mse(1.5, xs2, ys2)`.
:::
:::solution
The run ends at $w\approx1.938$ with a loss of about 2.442. At $w=1.5$ the loss is 9.32 and at $w=3$ it is 42.92, so those are worse, and no knob does better than about 2.44. The outputs sit about 3 units above where a line through zero can reach at the left end, since the table is near $1.5x+3$. Raising $w$ tilts the whole line and lifts the right end more than the left, so the best knob is a compromise, too low at the left end and too high at the right. A line with a free height could do much better.
:::
:::taught
A rule of the form $w\cdot x$ can only draw lines through zero, so some tables are out of its reach.
:::
:::
