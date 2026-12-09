---
title: The bowl
---

Three values of $w$ are too few to tell where the lowest point of $L$ lies. To see the whole function we want its value at hundreds of knobs, and a picture to put them in. The program for the values is a loop. `range` gives only whole numbers, so to step through $-1, -0.97, -0.94$ and on to $5$ we count with `i` and build each knob from it.

:::python
```python
from random import Random

def scatter(seed):
    rng = Random(seed)
    xs = [i - 9.5 for i in range(20)]
    ys = [round(2 * x + rng.uniform(-3, 3), 1) for x in xs]
    return xs, ys

def mse(w, xs, ys):
    errors = [w * x - y for x, y in zip(xs, ys)]
    return sum(e * e for e in errors) / len(errors)

xs, ys = scatter(3)
knobs = [-1 + 0.03 * i for i in range(201)]
losses = [mse(w, xs, ys) for w in knobs]
best = losses.index(min(losses))
print(len(knobs), round(knobs[best], 2), round(min(losses), 2))
```
Two hundred and one knobs, and the lowest loss among them.
:::

The lowest of the 201 knobs is $w=2.09$, with a loss of 2.37, a little better than the 2.68 at $w=2$. The best knob sits between the whole numbers the last problem tried.

Paper would have taken an afternoon to give those 201 numbers, which is why tables of numbers become pictures on a computer. The library that draws them is {term: matplotlib}. It is not run on this page, because the page's Python has no drawing surface, but in a notebook five lines do it. Pass the values across and the values up, name the axes, and ask to see the result.

```python
import matplotlib.pyplot as plt

plt.plot(knobs, losses)
plt.xlabel("w, the knob")
plt.ylabel("L(w), mean squared error")
plt.show()
```

Before moving anything, say where you expect the picture to have its lowest point: it was 2.09, and the curve should be high at both ends, since a knob of -1 or 5 misses every point badly. Then drag the knob in the next figure and watch the line on the left and the dot on the right.

:::widget miss
Drag the number or the dot. The line on the left is the guess for that knob, and the dot on the right is its mean miss on all twenty points.
:::

The picture is a bowl: one lowest point, rising on both sides, steeper the farther out you go. It is the plot of a squared quantity, and the smooth bottom comes from the squaring, and why is left unexplained here. Keep this plot and its code. The chapter after this one, *Downhill*, starts from it.

Use the other word in the widget and the curve is different. The mean absolute error is made of straight pieces that bend at each point's own knob value, and its lowest point is a corner and not a smooth bottom. Both curves are drawn below on the same knob axis, each with its own height scale.

:::figure
```fig
const xs=Array.from({length:20},(_,i)=>i-9.5), ys=[-20.6,-16.7,-15.8,-12.4,-10.2,-11.6,-9.9,-3.0,-4.4,-2.6,4.0,2.8,7.0,6.9,9.8,8.9,13.8,17.2,17.1,20.4];
const ws=Array.from({length:201},(_,i)=>-1+0.03*i);
const f=(w,k)=>xs.reduce((s,x,i)=>s+(k?Math.abs(w*x-ys[i]):(w*x-ys[i])**2),0)/20;
const panel=(x0,k,label)=>{
  const v=ws.map(w=>f(w,k)), top=Math.max(...v), m=v.indexOf(Math.min(...v));
  const px=i=>x0+i*240/200, py=y=>200-y*190/top;
  return [line(x0,200,x0+240,200,'s-ghost'),
    path('M'+v.map((y,i)=>px(i).toFixed(1)+' '+py(y).toFixed(1)).join('L'),'none s-ink thick'),
    circle(px(m),py(v[m]),5,'gold'),
    text(x0+120,222,label,{cls:'small'})];
};
return svg(540,232, panel(10,0,'squared: a smooth bowl'), panel(290,1,'absolute: a corner at the bottom'));
```
Mean squared error and mean absolute error against the knob, from $-1$ to $5$; the {gold: gold dot} is the lowest of the 201.
:::

Which of the two scores is more swayed by one wild point? Last page showed it at one knob. Here is where the bottom itself goes when the last output is raised by 20.

:::python
```python
def score(w, xs, ys, kind):
    errors = [w * x - y for x, y in zip(xs, ys)]
    if kind == "square":
        return sum(e * e for e in errors) / len(errors)
    return sum(abs(e) for e in errors) / len(errors)

wild = ys[:-1] + [ys[-1] + 20]
for kind in ("square", "absolute"):
    for table in (ys, wild):
        losses = [score(w, xs, table, kind) for w in knobs]
        print(kind, round(knobs[losses.index(min(losses))], 2))
```
The lowest knob for each score, on the table as it is and with one wild output.
:::

The squared bottom moves from 2.09 to 2.39. The absolute bottom sits at 2.12 both times. One wild point drags the squared score's best knob a long way and leaves the other's where it was.

:::try P4 answer="2" ask="Where does the rule stop?"
**Before you turn the page.** You cannot see the bowl: all you can do is ask for $L$ at a knob you name, and each question costs time. Use the three-point table from before, where $L(w)=\frac13\left[(w-2)^2+(2w-3)^2+(3w-7)^2\right]$. Start at $w=0$ and use this rule: ask for $L$ at the knob $0.5$ above the current one and at the knob $0.5$ below it; move to whichever of the two beats the current knob; stop when neither does. Where do you stop, and how many times did you ask for $L$?

:::hint
At $w=0$, $L(0)=62/3$. Ask for $L(0.5)$ and $L(-0.5)$.
:::
:::hint
Moving up is better each time, until a step up is no better than staying.
:::
:::hint
At $w=2$ the neighbors are $L(2.5)$ and $L(1.5)$. Compare each with $L(2)=2/3$.
:::
:::solution
$L(0)\approx20.67$, and $L(0.5)\approx 12.17$ beats it, so move to 0.5. From there each step up wins in turn: $L(1)=6$, $L(1.5)\approx 2.17$, $L(2)\approx0.667$. At $w=2$ the neighbors are $L(2.5)=1.5$ and $L(1.5)\approx2.17$, both worse, so the rule stops at $w=2$. That is four moves and a fifth round that finds no better neighbor, each round asking for two values of $L$, plus the starting value: eleven evaluations in all. But the lowest point of this $L$ is near $2.07$, so a step of $0.5$ is too coarse to find it.
:::
:::taught
Trying a neighbor on each side finds a low point, to within the size of the step.
:::
:::
