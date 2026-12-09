---
title: The rule
---

At $w=0$ the slope of the error is -22.5. Negative means the error falls as $w$ rises, so the knob should go up, and a steep slope suggests a long way to go. Both facts fit in one line of arithmetic: take the old knob, and subtract a small number times the slope. The slope is negative, so subtracting it moves $w$ up.

$$w_{\text{new}} = w_{\text{old}} - \eta\cdot\frac{dL}{dw}$$

The small number $\eta$ (the Greek letter eta) is the {term: learning rate}, and what sets it is the business of the next page. For now take $\eta=0.05$. The minus sign matters and is easy to lose: the slope points uphill, so we step against it. Here is the whole loop, using the slope formula from the last page and nothing else.

:::python
```python
xs = [1, 2, 3, 4]
ys = [2, 2, 5, 6]

def L(w):
    return sum((w * x - y) ** 2 for x, y in zip(xs, ys)) / len(xs)

def slope(w):
    return sum(2 * (w * x - y) * x for x, y in zip(xs, ys)) / len(xs)

w, eta = 0.0, 0.05
for step in range(8):
    w = w - eta * slope(w)
    print(step + 1, round(w, 4), round(L(w), 4))
```
:::

The first line printed is `1 1.125 1.4297`. The knob has moved from 0 to 1.125, because $0-0.05\times(-22.5)=1.125$, and the error has fallen from 17.25 to 1.4297. Then 1.4062, 1.4766, 1.4941, and by step eight the knob is 1.5 and the error 0.375, where trial and nudge ended on the first page. The steps shrink: they are 1.125, then 0.28, then 0.07. The slope flattens as the knob nears the bottom, and a step is proportional to the slope, so the machine slows down by itself as it arrives.

Count the cost. Each step called `slope` once, which is one pass over the table, and tried nothing. Eight steps did what fifteen steps of trial and nudge did, with no extra runs for trying a direction.

This is the first of the answers that return throughout the book. We call such an answer a {term: Key}: a reply to one of the Five Questions that will keep coming back under different names, and that is taught once and recognized afterward. This one answers the question *how is a good one found*, and its fixed sentence is the following.

:::law "Downhill"
Nudge every knob a little in the direction that lowers the error.
:::

Its fixed picture is a ball on the error curve with an arrow showing which way it would roll.

:::figure
```fig
const L = w => 7.5 * w * w - 22.5 * w + 17.25, X = w => 20 + w * 150, Y = v => 236 - v * 12;
const pts = Array.from({ length: 61 }, (_, i) => i * 0.05).map(w => [X(w), Y(L(w))]);
const d = 'M' + pts.map(p => p.map(v => +v.toFixed(1)).join(' ')).join('L');
const y0 = Y(L(0.4));
return svg(480, 245, line(X(0), Y(0), X(3), Y(0), 's-ghost'), path(d, 'none s-ink thick'),
  line(X(0.1), Y(14.4), X(0.7), Y(4.5), 's-gold thick'),
  line(X(0.4), y0, X(1.2), y0, 's-blue thick'), poly([[X(1.2) + 10, y0], [X(1.2), y0 - 5], [X(1.2), y0 + 5]], 'blue'),
  circle(X(0.4), y0, 7, 'red'),
  text(X(0.1) - 6, Y(14.4) - 10, 'slope', { cls: 't-gold', anchor: 'start' }), text(X(0.8), y0 - 12, 'step: minus η times slope', { cls: 't-blue', anchor: 'start' }));
```
The {red: ball} sits where the {gold: slope} is negative, so the {blue: step} goes right.
:::

Now try it yourself. The point below is on the error curve. Press *step downhill* and it moves by minus the step size times the slope, and the size of the step is a number you can drag. Before you press anything, say whether a step of 0.1 from this start will land on the same side of the bottom or across it.

:::widget downhill a=7.5 m=1.5 c=0.375 w=0.4 eta=0.04
The curve is the error $L$ of the table, the bottom is at $w=1.5$, and the line through the point is its slope.
:::

:::try P4 answer="2.25; 1.125" ask="w after step one; after step two"
**Try it now.** Start at $w=0$ with $\eta=0.1$, twice as large as before. Compute by hand, using $dL/dw=15w-22.5$ for this table, where $w$ lands after one step and after two. Then say what happened relative to the bottom at 1.5.

:::hint
The first slope is -22.5. The step is $-0.1\times(-22.5)$.
:::
:::hint
After one step the knob is at 2.25, past the bottom. The slope there is $15\times2.25-22.5$.
:::
:::solution
Step one: $0-0.1\times(-22.5)=2.25$. The slope there is 11.25, so step two is $2.25-0.1\times11.25=1.125$. The first step overshot the bottom at 1.5 and landed 0.75 beyond it, and the second came back to 0.375 short of it.
:::
:::taught
A step too long carries the knob over the bottom; the slope on the far side points back.
:::
:::
