---
title: One number for the table
---

The three points of the last problem gave squared errors of 0, 1 and 1. Their total is 2, and spread over three points that is $2/3$ each. A total is the wrong thing to report, because it grows with the table: copy every row twice and the total doubles while the machine is no worse. The average does not. So the score of a knob is the {term: mean squared error}, the total of the squared errors divided by the number of examples $N$.

Writing that out for $N$ examples needs a shorthand for "add up one term for every row". The shorthand is $\Sigma$, the Greek capital sigma, and it reads "add up". Under it goes where the row number starts, above it where it stops, and after it the term to add:

$$L(w)=\frac1N\sum_{i=1}^{N}\left(\hat y^{(i)}-y^{(i)}\right)^2 .$$

In words: for each row from the first to the $N$-th, take the guess for that row, subtract the truth for that row, square it, add all of those up, and divide by $N$. The letter $L$ stands for the machine's {term: loss}, a word we will keep, and a loss is any number that is low when the machine is doing well. There is nothing in the formula that a `for` loop does not do. The loop is the $\Sigma$.

:::python
```python
from random import Random

def scatter(seed):
    rng = Random(seed)
    xs = [i - 9.5 for i in range(20)]
    ys = [round(2 * x + rng.uniform(-3, 3), 1) for x in xs]
    return xs, ys

def mse(w, xs, ys):
    total = 0
    for x, y in zip(xs, ys):
        total += (w * x - y) ** 2
    return total / len(xs)

xs, ys = scatter(3)
for w in (1, 2, 3):
    print(w, round(mse(w, xs, ys), 2))
```
`mse` is $L$: a loop that adds up squared errors, then divides by the number of examples.
:::

At $w=1$ the loss is 42.31, at $w=2$ it is 2.68 and at $w=3$ it is 29.54. Of the three knobs the middle one is far the best, and for the first time the comparison is a number on each side. The plain sum from the last page gave -0.7 for all three.

Look at what the formula holds still and what it lets go. The data table is fixed: the $x^{(i)}$ and $y^{(i)}$ are the same on every line of the sum. The only thing that varies from one evaluation to the next is the knob $w$, which enters through $\hat y^{(i)}=w\cdot x^{(i)}$. So $L$ is a function of the knob. In the chapter on numbers and names a function took an input and gave an output, and we drew it by tabulating pairs. Here the input is $w$ and the output is the mean squared error on this table. A reader who has drawn $f(x)$ many times will want to draw $L$ against $x$, and that is the wrong picture. The $x$'s are 20 fixed numbers inside the machine. The horizontal axis of $L$ is the knob.

This also changes what a good machine is. The best knob is the one for which $L(w)$ is smallest, and finding it is a question about a function of one number, which is something we know how to look at.

:::try P3 answer="14/3" ask="What is L(3)?"
**Try it now.** Take the three points $(1,2)$, $(2,3)$, $(3,7)$ again. Write $L(w)$ with the $\Sigma$ for $N=3$ and then compute $L(1)$, $L(2)$ and $L(3)$ by hand. Which of the three knobs scores best? Is that knob the best one possible?

:::hint
$L(1)$ uses the errors $1-2$, $2-3$ and $3-7$.
:::
:::hint
The errors at $w=3$ are $3-2$, $6-3$ and $9-7$.
:::
:::hint
At $w=3$ the squared errors are 1, 9 and 4.
:::
:::solution
$L(w)=\frac13\sum_{i=1}^{3}(w\,x^{(i)}-y^{(i)})^2=\frac13\left[(w-2)^2+(2w-3)^2+(3w-7)^2\right]$. At $w=1$ the squares are $1,1,16$ and $L(1)=18/3=6$. At $w=2$ they are $0,1,1$, so $L(2)=2/3$. At $w=3$ they are $1,9,4$, so $L(3)=14/3$. Of the three, $w=2$ scores best. It need not be the best of all knobs: nothing above has tried $2.1$ or $1.9$, and one cannot say from three numbers where between them the lowest point lies.
:::
:::taught
The score of a knob is a function of the knob, with the table held fixed.
:::
:::
