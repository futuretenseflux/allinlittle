---
title: A line that misses zero
---

The second table sits near a line that crosses the up-axis at 3, and a guess of the form $w\cdot x$ cannot cross anywhere but at 0. The best it managed was a loss of 2.44 at $w=1.94$, and the figure shows what that looks like: the guess line starts too low on the left, where the dots are around 3 and it is near 1, and finishes too high on the right.

:::figure
```fig
const ys=[3.0,5.2,5.8,5.5,6.7,7.4,8.6,9.6,8.9,9.6,11.9,11.9,13.3,12.5,14.1,15.4,15.2,17.4,18.1,17.1];
const sx=x=>20+x*50, sy=y=>230-y*11.5, X=i=>(i+1)/2;
return svg(540,240,
  line(20,230,530,230,'s-ghost'), line(20,8,20,238,'s-ghost'),
  line(sx(0),sy(0),sx(10.2),sy(1.938*10.2),'s-red thick'),
  line(sx(0),sy(2.943),sx(10.2),sy(1.508*10.2+2.943),'s-blue thick'),
  ys.map((y,i)=>circle(sx(X(i)),sy(y),4,'ink')));
```
The second table. The {red: red line} is the best $w\cdot x$ can do; the {blue: blue line} has a second knob that lifts it.
:::

The fix is a second knob, an {term: offset}, which we write $b$: after multiplying, add it. That is the multiply-then-add rule whose graph, back in *Numbers and names*, was a straight line that need not pass through zero.

$$\hat y = w\cdot x + b.$$

The offset is the height of the line where $x=0$, and $w$ is still its tilt. The loss now depends on two numbers, $L(w,b)$, one more argument than before and the same recipe: a loop over the table, with the data held fixed. Plotting a function of two numbers is harder than one, so fix $b$ at three values and draw $L$ against $w$ for each.

:::python
```python
from random import Random

def scatter2(seed):
    rng = Random(seed)
    xs = [(i + 1) / 2 for i in range(20)]
    ys = [round(1.5 * x + 3 + rng.uniform(-1, 1), 1) for x in xs]
    return xs, ys

def mse_wb(w, b, xs, ys):
    return sum((w * x + b - y) ** 2 for x, y in zip(xs, ys)) / len(xs)

xs, ys = scatter2(1)
knobs = [-1 + 0.03 * i for i in range(201)]
for b in (0, 3, 6):
    losses = [mse_wb(w, b, xs, ys) for w in knobs]
    i = losses.index(min(losses))
    print(b, round(knobs[i], 2), round(losses[i], 2))
```
For each value of $b$: the best $w$ along that line of the plot, and the loss there.
:::

:::figure
```fig
const xs=Array.from({length:20},(_,i)=>(i+1)/2), ys=[3.0,5.2,5.8,5.5,6.7,7.4,8.6,9.6,8.9,9.6,11.9,11.9,13.3,12.5,14.1,15.4,15.2,17.4,18.1,17.1];
const ws=Array.from({length:201},(_,i)=>-1+0.03*i);
const L=(w,b)=>xs.reduce((s,x,i)=>s+(w*x+b-ys[i])**2,0)/20;
const px=w=>20+(w+1)*80, py=y=>215-y*1.5, cls=['s-red','s-gold','s-blue'];
return svg(520,240, line(20,215,500,215,'s-ghost'),
  [0,3,6].map((b,k)=>path('M'+ws.map(w=>px(w).toFixed(1)+' '+py(L(w,b)).toFixed(1)).join('L'),'none thick '+cls[k])),
  text(px(1.94),py(2.44)+16,'b = 0',{cls:'small'}), text(px(1.49),py(0.41)+16,'b = 3',{cls:'small'}), text(px(1.07),py(2.55)+16,'b = 6',{cls:'small'}),
  text(505,208,'w',{cls:'it small',anchor:'end'}));
```
$L$ against $w$ for $b=0$ ({red: red}), $b=3$ ({gold: gold}) and $b=6$ ({blue: blue}), clipped at the top of the picture.
:::

The three bowls have different bottoms, and the lowest of them is at $b=3$, where the best $w$ is 1.49 and the loss is 0.41. The best $w$ depends on $b$: at $b=0$ it is 1.94 and at $b=6$ it is 1.07. The two knobs cannot be set independently, so the finder takes them in turn. Each pass nudges $w$ up and down, keeps the better, then does the same for $b$. A pass now asks for four losses, where before it asked for two.

:::python
```python
calls = 0
def nudge_fit_wb(xs, ys, w, b, delta, tol):
    global calls
    best = mse_wb(w, b, xs, ys)
    calls += 1
    while delta > tol:
        moved = False
        for dw, db in ((delta, 0), (0, delta)):
            up = mse_wb(w + dw, b + db, xs, ys)
            down = mse_wb(w - dw, b - db, xs, ys)
            calls += 2
            if up < best:
                w, b, best, moved = w + dw, b + db, up, True
            elif down < best:
                w, b, best, moved = w - dw, b - db, down, True
        if not moved:
            delta = delta / 2
    return w, b, best
```
The two-knob finder: each pass nudges $w$, then $b$, and halves the nudge only if neither moved.
:::

:::python
```python
w, b, best = nudge_fit_wb(xs, ys, 0, 0, 1, 0.001)
print(round(w, 3), round(b, 3), round(best, 3), calls)
```
Both knobs start at 0 and the nudge at 1.
:::

The finder ends at $w=1.508$ and $b=2.943$, close to the 1.5 and 3 that the table was made around, with a loss of 0.409 where one knob could do no better than 2.44. It took 233 calls to `mse_wb`. The one-knob finder, started the same way on the first table, took 33. Each pass now asks four times instead of two, and a machine with a thousand knobs would ask two thousand times per pass.

Now the machine can be described completely. It is given a table of $N$ examples, each an input with an output. Its answers have the shape of a straight line, $\hat y=w\cdot x+b$, which assumes before seeing anything that outputs rise or fall at a steady rate with the input. Good means a small mean squared error on the table. It finds a good answer by trial and nudge, and that happens before use: afterwards, giving the machine a new input costs one multiplication and one addition. Why believe it? So far the only evidence is the error on the very table it was fitted to, and the table says nothing about inputs it has not seen. That worry has a chapter of its own, *The bet*.

Set this card beside the one for the carry adder in *Numbers and names*. The adder was given a rule, and its numbers were written by whoever wrote the rule. This machine is given examples, and its two numbers were found by trying.

:::ledger
### The card
**Linear fit by trial and nudge.** Given: a table of $N$ examples, each an input $x^{(i)}$ and an output $y^{(i)}$. Shape: a straight line, $\hat y=w\cdot x+b$, with two knobs. Goal: the smallest mean squared error on the table. Finder: before use, trial and nudge on each knob in turn, halving the nudge when neither neighbor is better; at use, one multiply and one add. Evidence: the error on the same table, and nothing yet about new examples.

### Moved
From the carry adder: **Given**, examples instead of a rule; **Finder**, the numbers of the rule are found by trying and not written by a person.

### Kept
$\hat y$, $w$, $b$, $x^{(i)}$, $y^{(i)}$, $N$; error $\hat y-y$, squared and absolute; $L(w)=\frac1N\sum(\hat y^{(i)}-y^{(i)})^2$, a function of the knobs with the table held fixed; the error curve and the code that draws it; `mse`, `nudge_fit` and the call tally.

### Left open
A low error on the table says nothing about new points, and squared error is a choice with a reason still to come.

### The next question
Every pass asks for the loss twice per knob only to learn which way is down, yet the curve at any knob is smooth. Perhaps its shape right where we stand already says which way is down, without trying either side. The next chapter, *Downhill*, takes that up.
:::
