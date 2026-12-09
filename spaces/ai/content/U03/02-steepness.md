---
title: Steepness
---

A road climbs from a village at the 1 mark to a farm at the 5 mark, and the farm is at height 4 where the village is at height 1. Walk the road and you cover a run of 4 along the ground and a rise of 3 in the air. The road's {term: slope} is the rise divided by the run, here $3/4$. It says how much height you gain for each step along, and any stretch of the road gives the same number, because the road is straight.

:::figure
```fig
const X = v => 30 + v * 60, Y = v => 200 - v * 40;
return svg(340, 215, line(X(0), Y(0), X(5.4), Y(0), 's-ghost'), line(X(0), Y(0), X(0), Y(4.8), 's-ghost'),
  line(X(0.6), Y(0.45), X(5.4), Y(4.05), 's-ink thick'),
  line(X(1), Y(1), X(5), Y(1), 's-blue thick'), line(X(5), Y(1), X(5), Y(4), 's-red thick'),
  circle(X(1), Y(1), 4, 'ink'), circle(X(5), Y(4), 4, 'ink'),
  text(X(3), Y(1) + 20, 'run 4', { cls: 't-blue' }), text(X(5) + 12, Y(2.5) + 5, 'rise 3', { cls: 't-red', anchor: 'start' }));
```
Two points on a road, the {blue: run} along the ground between them and the {red: rise} up to the second.
:::

Walk from the farm back down and the rise is negative, so the slope is negative. A road that never climbs has slope 0. The sign says which way the road tilts, and the size says how hard. In code, with a point written as a pair:

:::python
```python
def slope(p, q):
    return (q[1] - p[1]) / (q[0] - p[0])

print(slope((1, 1), (5, 4)))
print(slope((1, 5), (4, 2)))
print(slope((0, 3), (6, 3)))
```
The second road falls 3 over a run of 3. The third is flat.
:::

It prints 0.75, -1.0 and 0.0. Take care with one thing now, because the chapter will use the word twice. The machine's guess, $\hat y = w\cdot x$, draws a straight line, and the knob $w$ is that line's slope. That is one slope. What we are after is a different one: the steepness of the error curve, where the knob $w$ runs along the ground and the error $L$ is the height. When the two might be confused, we call the first the {term: line slope} $w$ and the second the error slope.

The error curve is not straight, so it has no single slope. But look at it the way the road looked from the farm. On our table the error curve is $L(w)=7.5w^2-22.5w+17.25$, and at $w=2$ it stands at 2.25. From far away it is a bowl. Move in until the screen holds only the stretch from 1.9 to 2.1, and the bowl has almost gone; what is left is a ramp. Closer again, from 1.99 to 2.01, and the eye cannot tell it from a ruled line.

So do to the ramp what we did to the road. Go a little way along, of length $h$, see how far the error has risen, and divide.

:::figure
```fig
const L = w => 7.5 * w * w - 22.5 * w + 17.25, X = w => 20 + w * 150, Y = v => 236 - v * 12;
const pts = Array.from({ length: 61 }, (_, i) => i * 0.05).map(w => [X(w), Y(L(w))]);
const d = 'M' + pts.map(p => p.map(v => +v.toFixed(1)).join(' ')).join('L');
return svg(480, 245, line(X(0), Y(0), X(3), Y(0), 's-ghost'), path(d, 'none s-ink thick'),
  line(X(2), Y(2.25), X(3), Y(17.25), 's-red thick'), line(X(1.7), Y(0), X(2.6), Y(6.75), 's-gold thick'),
  circle(X(2), Y(2.25), 5, 'ink'), circle(X(3), Y(17.25), 5, 'red'),
  text(X(2.5) + 12, Y(10), 'h = 1: 15', { cls: 't-red', anchor: 'start' }), text(X(2.6) + 8, Y(6.75) + 4, 'h → 0: 7.5', { cls: 't-gold', anchor: 'start' }));
```
From $w=2$, the {red: line through the curve one step along} climbs steeply. The {gold: line it settles toward} is much flatter.
:::

:::python
```python
def L(w):
    return sum((w * x - y) ** 2 for x, y in zip([1, 2, 3, 4], [2, 2, 5, 6])) / 4

for h in [1, 0.1, 0.01, 0.001]:
    print(h, round((L(2 + h) - L(2)) / h, 4))
```
:::

With $h=1$ the error climbs from 2.25 to 17.25, which is 15 up for 1 along. With $h=0.1$ the quotient is 8.25, then 7.575, then 7.5075. Each time the step shrinks, the answer changes by less, and the number it closes on is 7.5. We never set $h$ to zero, and we have no need to: nothing divided by nothing says nothing. What we have is a row of honest measurements, each over a shorter stretch than the last, agreeing on one number.

That number is the steepness of the curve at the single point $w=2$. It is positive, so at $w=2$ the error rises as $w$ rises, and the way down is to make $w$ smaller. We learned that without running the machine at 1.9. The number is called the {term: derivative} of $L$ at $w=2$, and it is written $dL/dw$: the change in $L$ per small change in $w$.

:::try P2 answer="-7.5" ask="What do the quotients settle on?"
**Try it now.** Run the same program at $w=1$ instead of 2: take $h=1,0.1,0.01,0.001$ and compute $(L(1+h)-L(1))/h$. What number do the quotients settle on, and which way is downhill?

:::hint
Change the 2 to a 1 in both places where $w$ appears.
:::
:::hint
At $h=1$ the quotient is 0.0, because $L(2)=L(1)$. That is still an honest answer for that stretch. Keep shrinking $h$.
:::
:::solution
The quotients are 0.0, -6.75, -7.425 and -7.4925, closing on -7.5. The slope is negative, so the error falls as $w$ rises, and downhill is to the right.
:::
:::taught
The derivative at a point is the number the quotients settle on as the step shrinks; its sign points uphill.
:::
:::
