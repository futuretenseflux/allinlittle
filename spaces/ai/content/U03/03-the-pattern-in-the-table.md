---
title: The pattern in the table
---

Settling a quotient by hand at every point we care about would take forever, and our curve is only one of many. So we collect settled slopes in a table and look for a pattern. The program takes $h=0.001$ and computes the quotient for the curves $w^2$ and $w^3$ at seven values of $w$.

:::python
```python
h = 0.001
for w in [-3, -2, -1, 0, 1, 2, 3]:
    q2 = ((w + h) ** 2 - w ** 2) / h
    q3 = ((w + h) ** 3 - w ** 3) / h
    print(w, round(q2, 3), round(q3, 3))
```
:::

The middle column reads $-5.999, -3.999, -1.999, 0.001, 2.001, 4.001, 6.001$. Each entry is twice $w$, give or take about 0.001, which is the size of $h$. The last column reads $26.991, 11.994, 2.997, 0.0, 3.003, 12.006, 27.009$, and is three times $w^2$ to the same accuracy: $3\times9=27$, $3\times4=12$, $3\times1=3$.

A pattern in a table is a guess, and the algebra can say why it holds. Expand $(w+h)^2$. It is $w^2+2wh+h^2$, an array of $w$ by $w$ with two strips of width $h$ along the sides and a small square $h$ by $h$ in the corner. Take away $w^2$, and divide by $h$:

$$\frac{(w+h)^2-w^2}{h}=\frac{2wh+h^2}{h}=2w+h.$$

The quotient is exactly $2w+h$, for every $h$ that is not zero. As $h$ shrinks, the $2w$ stays and the $h$ disappears, which is what the table showed: $2w$ plus a little. The same expansion for the cube gives $(w+h)^3=w^3+3w^2h+3wh^2+h^3$, so the quotient is $3w^2+3wh+h^2$, and what is left as $h$ shrinks is $3w^2$.

Both are cases of one rule. The slope of $w^n$ is $n\,w^{n-1}$: bring the power down in front, and lower the power by one. We have shown it for $n=2$ and $n=3$, and the same expansion carries it to larger $n$. It is the {term: power rule}. Two more rules let us handle a curve made of pieces. The slope of a sum is the sum of the slopes, since the rise of a sum is the sum of the rises. And a constant multiplier can be carried through: if every height is tripled, every rise is tripled. A constant on its own never rises, so its slope is 0.

:::move "slope piece by piece"
Take the slope of each term of a formula separately, then add them up. Reach for it whenever the formula is a sum of multiples of simple powers.
:::

Now the error curve. With data $(x^{(i)},y^{(i)})$ and $N$ rows, $L(w)=\frac1N\sum(w x^{(i)}-y^{(i)})^2$. Expand each square: $(wx-y)^2=x^2w^2-2xy\,w+y^2$. The terms are, in turn, a multiple of $w^2$, a multiple of $w$, and a constant. Their slopes are $2x^2w$, then $-2xy$, then 0, and putting them back together gives $2x(wx-y)$. Averaged over the table:

$$\frac{dL}{dw}=\frac1N\sum 2\,(\hat y^{(i)}-y^{(i)})\,x^{(i)}.$$

Read aloud: the slope of the error is the average of how wrong each guess was, times the input it was a guess for, doubled. When guesses run too high on positive inputs, the errors $\hat y-y$ are positive, so is the slope, and $w$ should come down. At $w=0$ every guess is 0, so every error is negative, and the slope is negative; $w$ should go up. A formula we derived deserves a check against something we trust, and we have the quotient from the last page.

:::python
```python
xs = [1, 2, 3, 4]
ys = [2, 2, 5, 6]

def L(w):
    return sum((w * x - y) ** 2 for x, y in zip(xs, ys)) / len(xs)

def slope(w):
    return sum(2 * (w * x - y) * x for x, y in zip(xs, ys)) / len(xs)

for w in [0, 1, 2]:
    print(w, slope(w), round((L(w + 0.0001) - L(w)) / 0.0001, 3))
```
The formula, then the quotient with $h=0.0001$.
:::

The rows are `0 -22.5 -22.499`, `1 -7.5 -7.499` and `2 7.5 7.501`. The formula agrees with the numbers to three decimals, and gives -7.5 and 7.5 where the last page's quotients were closing on them. When a derived slope matters, this check, the {term: numerical slope check}, is the cheap way to find a mistake in it.

:::try P3 answer="-34/3" ask="What is dL/dw at w = 1?"
**Before you turn the page.** A table has three rows: $(x,y)=(1,2),(2,4),(3,7)$, and the guess is $\hat y=w\cdot x$. Use the formula to compute $dL/dw$ at $w=1$, and say which way $w$ should move.

:::hint
Start with the three guesses at $w=1$, then the three errors $\hat y-y$.
:::
:::hint
The errors are $-1,-2,-4$. Multiply each by its $x$ and add, then multiply by $2/3$.
:::
:::solution
The products $(\hat y-y)x$ are $-1$, $-4$ and $-12$, which add to $-17$. The slope is $\frac{2}{3}\times(-17)=-\frac{34}{3}$, about $-11.33$. It is negative, so the error falls as $w$ rises, and $w$ should move up.
:::
:::taught
The slope of the error is the average of the doubled error times the input.
:::
:::
