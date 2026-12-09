---
title: Twenty measurements
---

Twenty measurements wait in the table that the next block makes. Each is a pair of numbers: an input, which we write $x$, and the output $y$ that was seen when the input was that. What they measure does not matter yet. The function makes them, and the 3 handed to it is a {term: seed}: a number that fixes the twenty pairs, so that everyone who runs the block gets the same table. How a seed manages that is left to the chapter called *Chance*.

:::python
```python
from random import Random

def scatter(seed):
    rng = Random(seed)
    xs = [i - 9.5 for i in range(20)]
    ys = [round(2 * x + rng.uniform(-3, 3), 1) for x in xs]
    return xs, ys

xs, ys = scatter(3)
print(len(xs))
print(xs[0], ys[0])
```
Blocks on a page share one Python session, like cells in a notebook, so run a page from the top.
:::

The first pair is an input of -9.5 with an output of -20.6. Plotted, all twenty pairs make a cloud that climbs from the lower left to the upper right and passes close to the middle of the picture.

:::figure
```fig
const ys=[-20.6,-16.7,-15.8,-12.4,-10.2,-11.6,-9.9,-3.0,-4.4,-2.6,4.0,2.8,7.0,6.9,9.8,8.9,13.8,17.2,17.1,20.4];
const sx=x=>270+x*25, sy=y=>125-y*5.2, X=i=>i-9.5;
return svg(540,250,
  line(10,125,530,125,'s-ghost'), line(270,8,270,242,'s-ghost'),
  line(sx(-10),sy(-20),sx(10),sy(20),'s-gold thick'),
  ys.map((y,i)=>circle(sx(X(i)),sy(y),4,'ink')),
  text(524,118,'x',{cls:'it small',anchor:'end'}), text(280,16,'y',{cls:'it small',anchor:'start'}));
```
The twenty examples as dots, and the {gold: line} that goes with a knob of 2.
:::

Every pair is an {term: example}, and the whole list is a {term: data table}. Its parts need names that can be written down. The $i$-th example has input $x^{(i)}$ and output $y^{(i)}$, and the number of examples is $N$, which is 20 here. The bracketed $(i)$ sits where a power would sit, but it is a row number: $x^{(3)}$ is the input in the third row, here $-7.5$, and has nothing to do with $x\times x\times x$. The book counts rows from 1. Python counts them from 0, so the third row is `xs[2]`.

Last chapter's machine guessed a time by multiplying a distance by a knob. This one guesses an output by multiplying an input by a knob $w$, and we write its guess with a hat to keep it apart from the true output in the table:

$$\hat y = w\cdot x.$$

Read it as "the machine's guess for $y$ is $w$ times $x$". The hat always means *the machine's guess*, whatever sits under it. The knob $w$ is the tilt of the guess line: for every step of one along, the line climbs by $w$. The gold line in the figure has $w=2$, and it passes through the middle of the cloud because every guess of this shape does: put in $x=0$ and out comes 0, whatever $w$ is.

:::python
```python
def guess(w, x):
    return w * x

for i in range(3):
    print(xs[i], ys[i], guess(2, xs[i]))
```
Each row: the input, the true output, and the guess when the knob is 2.
:::

For the first row the machine says -19.0 where the table says -20.6, so it guesses too high. In the second row it says -17.0 against -16.7, too low. The third is high again. Nothing so far says how to fold twenty such comparisons into one number, and without one number there is nothing for a knob to be nudged against.

:::try P1 answer="2.1" ask="What is the sum of the three gaps?"
**Before you turn the page.** Take the first three rows and the knob $w=2$. For each row, work out the guess and then the gap *guess minus truth*, keeping its sign: positive when the guess is too high, negative when too low. Add the three gaps. What do you get?

:::hint
The three guesses are in the output above. The truths are the second numbers on each line.
:::
:::hint
Row 1: $-19.0-(-20.6)$. Subtracting a negative number adds.
:::
:::hint
The gaps are $1.6$, $-0.3$ and a third you can find the same way.
:::
:::solution
The guesses are $-19.0$, $-17.0$ and $-15.0$, and the truths are $-20.6$, $-16.7$ and $-15.8$. The gaps are $-19.0-(-20.6)=1.6$, then $-17.0-(-16.7)=-0.3$, then $-15.0-(-15.8)=0.8$. Their sum is $1.6-0.3+0.8=2.1$.
:::
:::taught
A signed gap says which way the guess missed as well as by how much.
:::
:::
