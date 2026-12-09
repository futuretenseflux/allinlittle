---
title: The bill for trying
---

Every step of trial and nudge costs something, and so far we have not looked at the bill. Here is the one-knob machine again on a table small enough to keep in view: four inputs and four truths, a guess $\hat y = w\cdot x$, and the mean squared error $L(w)$ that scores a knob setting. The table is smaller than yours, so that the arithmetic in this chapter fits on a page.

:::python
```python
xs = [1, 2, 3, 4]
ys = [2, 2, 5, 6]

def L(w):
    return sum((w * x - y) ** 2 for x, y in zip(xs, ys)) / len(xs)

w, err, runs = 0.0, L(0.0), 1
for step in range(15):
    up, down = L(w + 0.1), L(w - 0.1)
    runs += 2
    if up < err and up <= down:
        w, err = w + 0.1, up
    elif down < err:
        w, err = w - 0.1, down
print(round(w, 1), round(err, 3), runs)
```
Start the knob at 0, and at each step try a little higher and a little lower. Keep whichever lowers the error.
:::

It prints `1.5 0.375 31`: after fifteen steps the knob sits at 1.5, the error is 0.375, and the machine's error function `L` was run 31 times. One of those runs scored the starting knob. The other thirty are two per step, the run at $w+0.1$ and the run at $w-0.1$, and only one of the two was ever kept.

That is the price of finding out which way is downhill by trying. It is small here, because running `L` means four multiplications. But the count does not depend on how much work one run is. It depends on the number of knobs. With two knobs, a step must try each knob up and down, so four extra runs. With three, six. A machine with $K$ knobs pays $2K$ extra runs of the whole machine at every single step, and the machines we will build later have knobs counted in millions, each run of them costing as much as everything above put together.

Nobody builds those machines this way, so something must replace the trying. Look at what the trying was for. Two numbers, $L(w+0.1)$ and $L(w-0.1)$, were compared in order to answer a single yes-or-no question: is the error lower to the left of the knob, or to the right? The answer is a direction. If the direction could be had without running the machine twice, a step would need no extra runs for trying, and with $K$ knobs it would not cost $2K$ more.

Hold that thought as a number, because the chapter called Chains will pay it off. Write it on a card and keep it: *trial and nudge costs two extra runs per knob per step.* The question for this chapter is whether the direction of lower error can be known from where the knob stands, without trying either side.

Here is what the picture says before we have any method. Plot $L$ against $w$, as in the last chapter, and it is a bowl. Stand on the left wall and the way down is to the right. Stand on the right wall and it is to the left. How steep the wall is where you stand seems to matter too: a steep wall suggests a long way to the bottom, and a flat stretch near the bottom suggests we are close. Direction and steepness are both properties of a place on the curve. So we need a way to measure steepness, and the place to start is with something whose steepness we already know how to measure.

:::try P1 answer="2000000" ask="How many extra runs per step?"
**Before you turn the page.** A machine has one million knobs. At each step, trial and nudge tries every knob a little up and a little down, one knob at a time, and keeps the best of those changes. How many extra runs of the machine does one step cost? Then say how many runs one step would cost if a single quantity could tell you the direction for every knob at once.

:::hint
Count the runs for one knob, then multiply.
:::
:::hint
Two per knob, because each knob is tried up and tried down.
:::
:::solution
Two million extra runs per step. If the direction of every knob could be calculated from a single run, a step would cost one run, plus whatever the calculation costs, which the next pages begin to find out.
:::
:::taught
The cost of trying grows with the number of knobs, so something other than trying has to point the way.
:::
:::
