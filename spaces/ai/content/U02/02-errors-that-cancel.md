---
title: Errors that cancel
---

You found three gaps: 1.6, -0.3 and 0.8. The first and third are guesses above the truth, the second a guess below. Call the gap on one example the {term: error}, written $\hat y-y$. It is positive when the guess is too high, negative when it is too low, and zero when the machine is right.

The first score anyone tries for a knob is the sum of the errors over all twenty rows. Here it is for four knobs, from a flat line at $w=0$ up to a steep one at $w=3$.

:::python
```python
from random import Random

def scatter(seed):
    rng = Random(seed)
    xs = [i - 9.5 for i in range(20)]
    ys = [round(2 * x + rng.uniform(-3, 3), 1) for x in xs]
    return xs, ys

def guess(w, x):
    return w * x

def errors(w, xs, ys):
    return [guess(w, x) - y for x, y in zip(xs, ys)]

xs, ys = scatter(3)
for w in (0, 1, 2, 3):
    print(w, round(sum(errors(w, xs, ys)), 1))
```
The plain sum of the errors, for four knobs.
:::

Every knob scores -0.7. The flat line, which ignores its input, ties with the best line on the page. The reason is in the table: its inputs run from -9.5 to 9.5, so for any knob the guesses $w\cdot x$ add up to zero, the high ones on the right cancelling the low ones on the left. At $w=3$ the guess line overshoots every point on the right and undershoots every point on the left, by amounts that match.

:::figure
```fig
const ys=[-20.6,-16.7,-15.8,-12.4,-10.2,-11.6,-9.9,-3.0,-4.4,-2.6,4.0,2.8,7.0,6.9,9.8,8.9,13.8,17.2,17.1,20.4];
const sx=x=>270+x*25, sy=y=>125-y*3.9, X=i=>i-9.5;
return svg(540,250,
  line(10,125,530,125,'s-ghost'), line(270,8,270,242,'s-ghost'),
  line(sx(-10),sy(-30),sx(10),sy(30),'s-ink'),
  ys.map((y,i)=>line(sx(X(i)),sy(y),sx(X(i)),sy(3*X(i)),(3*X(i)-y>0?'s-red':'s-blue')+' thick')),
  ys.map((y,i)=>circle(sx(X(i)),sy(y),3.5,'ink')));
```
With $w=3$, the {blue: blue bars} are guesses below the truth and the {red: red bars} guesses above it.
:::

So a score that adds the errors with their signs cannot be used, because it cannot tell a good knob from a bad one. The signs have to go before the adding. There are two ways to remove a sign. The {term: absolute error} is $|\hat y-y|$, the size of the miss with its direction thrown away. The {term: squared error} is $(\hat y-y)^2$, which is also never negative, because a negative number times itself is positive.

They differ in how they treat a large miss. Twenty misses of 1 total 20 by absolute error and 20 by squared error. One miss of 20 with nineteen exact guesses also totals 20 by absolute error, but 400 by squared error. Squaring lets one bad point outweigh a crowd of near misses. Whether that is a feature or a flaw depends on what the points are, and the chapter called *Surprise* gives a reason to prefer squares. For now it is a choice, made here because it gives a smooth curve in a few pages, and absolute error stays as the rival.

Here is the difference on the table. Raise the last output by 20, so one point is wild, and total both scores at $w=2$.

:::python
```python
def totals(w, xs, ys):
    es = errors(w, xs, ys)
    return round(sum(abs(e) for e in es), 2), round(sum(e * e for e in es), 2)

wild = ys[:-1] + [ys[-1] + 20]
print(totals(2, xs, ys))
print(totals(2, xs, wild))
```
Total absolute error and total squared error at $w=2$, before and after one point is moved.
:::

The absolute total goes from 27.3 to 47.3, a rise of 20, which is the size of the move. The squared total goes from 53.53 to 509.53, nearly ten times as much.

:::try P2 answer="2/3" ask="What is the mean squared error?"
**Before you turn the page.** Three points: $(1,2)$, $(2,3)$ and $(3,7)$, with $w=2$. Write the guess, the error and the squared error for each. Then find the plain sum of the errors, the average of the absolute errors, and the average of the squared errors. The plain sum should look better than the fit deserves.

:::hint
The guesses are 2, 4 and 6.
:::
:::hint
The errors are $0$, then $4-3$, then $6-7$.
:::
:::hint
The squared errors are 0, 1 and 1; an average is their total divided by 3.
:::
:::solution
The guesses are $2$, $4$, $6$ and the errors $\hat y-y$ are $0$, $1$, $-1$. The plain sum is $0$, which says the machine is perfect although it misses two of the three points. The absolute errors are $0,1,1$, with average $2/3$. The squared errors are $0,1,1$, with average $2/3$ as well; they agree here because every miss is 1 or 0 in size.
:::
:::taught
The plain sum of errors can be zero for a poor fit; sizes of errors cannot cancel.
:::
:::
