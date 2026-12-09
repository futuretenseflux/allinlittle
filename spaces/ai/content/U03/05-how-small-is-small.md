---
title: How small is small
---

The learning rate was 0.05 and nothing told us why. Try five values on the same table, starting at $w=0$ and taking twenty steps each, and write down the knob and the error where each one ends.

:::python
```python
xs = [1, 2, 3, 4]
ys = [2, 2, 5, 6]

def L(w):
    return sum((w * x - y) ** 2 for x, y in zip(xs, ys)) / len(xs)

def slope(w):
    return sum(2 * (w * x - y) * x for x, y in zip(xs, ys)) / len(xs)

for eta in [0.001, 0.05, 0.1, 0.13, 0.14]:
    w = 0.0
    for step in range(20):
        w = w - eta * slope(w)
    print(eta, round(w, 4), round(L(w), 4))
```
:::

The output has five rows. A rate of 0.001 ends at 0.3913 with error 9.5942: the machine is going the right way but crawls. Both 0.05 and 0.1 end at 1.5 with error 0.375, the bottom. A rate of 0.13 ends at 0.9623 with error 2.5436, which is worse than 0.05 or 0.1, and a rate of 0.14 ends at -8.5912 with error 764.1249, a long way worse than where it began. So a larger rate is not a faster one. Somewhere between 0.13 and 0.14 the steps stop helping and start hurting, and the widget shows where.

:::widget downhill a=7.5 m=1.5 c=0.375 w=0.4 eta=0.14
Predict a crossing, then step again and again: with this size, does each jump over the bottom come back shorter or longer? Drag the size down until it settles.
:::

To find the edge exactly, use the simplest bowl there is, $L=a\,w^2$, with its bottom at $w=0$ and a positive number $a$ setting how narrow the bowl is. Its slope is $2aw$, by the power rule and the constant multiplier, so one step takes the knob to

$$w-\eta\cdot 2aw=(1-2a\eta)\,w.$$

Every step multiplies the knob by the same number $r=1-2a\eta$. After $k$ steps the knob is $r^k$ times where it started. If $r$ lies strictly between $-1$ and 1, the powers shrink to nothing and the machine settles. If $r$ is positive but smaller than 1 it creeps in from one side. If $r$ is negative it jumps from side to side of the bottom, each time by a smaller amount, as long as $r$ is above $-1$. If $r$ is below $-1$, each jump is longer than the last, and the knob flies away: that is {term: divergence}. The edge is $r=-1$, that is $1-2a\eta=-1$, so $\eta=1/a$: steady improvement for $0<\eta<1/a$ and flying apart beyond it. At exactly $\eta=1/(2a)$, $r$ is 0 and one step lands on the bottom.

Our table's error is $7.5(w-1.5)^2+0.375$, a bowl of this form with $a=7.5$, moved to a bottom at 1.5 and a floor of 0.375. The edge is $1/7.5=0.1333$. That explains the five rows: 0.13 has $r=-0.95$, almost at the edge and still jumping, and 0.14 has $r=-1.1$. It also says 0.0667 is the single best rate for this table.

There is one more thing the bowl can give us. At the bottom the slope is 0, since the curve is neither rising nor falling there. For our table the slope formula is $15w-22.5$, and setting it to 0 gives $w=1.5$ in one line, with no stepping at all. For any table, setting $\frac{2}{N}\sum(wx-y)x=0$ gives

$$w=\frac{\sum x\,y}{\sum x^2},$$

which is $45/30=1.5$ here. That is a {term: closed-form solution}: the answer written as a formula, found by solving an equation. Descent arrived at the same knob. The closed form exists because this machine is the simplest there is. For most machines in this book no such formula is known, and descent still works, since all it asks is that a slope can be computed.

:::try P5 answer="-1.5; 2.25" ask="w after step one; after step two"
**Find the crime.** Someone claims that descent on $L=5w^2$ with $\eta=0.25$ converges, since the rate is small. Starting from $w=1$, compute the first two steps, and say what the formula $1/a$ predicts.

:::hint
The slope of $5w^2$ is $10w$.
:::
:::hint
Each step multiplies $w$ by $1-2a\eta$. What is that for $a=5$, $\eta=0.25$?
:::
:::solution
The multiplier is $1-2\times5\times0.25=-1.5$. From $w=1$ the knob goes to $-1.5$, then to $2.25$, then $-3.375$. The edge is $\eta=1/5=0.2$, and 0.25 is past it, so descent does not converge. A rate that is small in absolute terms can still be too large for a narrow bowl.
:::
:::taught
Whether a learning rate is small enough depends on how narrow the bowl is.
:::
:::
