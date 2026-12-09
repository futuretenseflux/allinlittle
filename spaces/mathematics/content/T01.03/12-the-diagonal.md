---
title: The diagonal
---

The fractions have been packed as closely as arithmetic allows. Between any two there is a third, there is no smallest and no gap, and a comb of ticks with denominators up to 24 already looks almost solid. It seems nothing could be left. Here is a way to test that.

Lay four unit squares into one square of side 2. Join the midpoints of its four sides. The tilted square so made has, for each side, the diagonal of one unit square. Its area is that of the big square, 4, less four corners that are each half a unit square, 4 less 2.

:::figure
```fig
const x0 = 28, y0 = 14, s = 120, P = (i, j) => [x0 + i * s, y0 + j * s];
return svg(280, 268,
  poly([P(1, 0), P(2, 1), P(1, 2), P(0, 1)], 'gold'),
  grid({ x: x0, y: y0, rows: 2, cols: 2, size: s, cls: 'none s-ghost' }),
  line(...P(0, 1), ...P(1, 0), 's-red thick'),
  text(x0 + s * .38, y0 + s * .5, 'd', { cls: 'it t-red' }));
```
The {gold: gold square} has area $2$, and its side $d$ is the diagonal of a unit square.
:::

So the diagonal $d$ of a unit square satisfies $d\cdot d=2$, for the area of a square is its side times itself. Swing that diagonal along the line from $0$ with a compass, and it ends at a definite point. Is that point one of our fractions? Then some fraction multiplied by itself gives $2$.

Search. $\left(\frac32\right)^2=\frac94$, a little too big. $\left(\frac75\right)^2=\frac{49}{25}$, a little too small. Then $\left(\frac{17}{12}\right)^2=\frac{289}{144}$, $\left(\frac{41}{29}\right)^2=\frac{1681}{841}$ and $\left(\frac{99}{70}\right)^2=\frac{9801}{4900}$, each closer than the last, and each missing in the same odd way. The numerators are $49=2\cdot25-1$ and $289=2\cdot144+1$, then $1681=2\cdot841-1$ and $9801=2\cdot4900+1$. Always out by one, never exact.

If every point of the line were a fraction, then fractions would have to do what the diagonal does, and some fraction would square to exactly $2$. Whether one does is the first question of the chapter called *Powers, roots and the irrational*.

:::ledger
### What now exists
The integers $\mathbb Z$ are the whole numbers with their opposites, and subtraction always works. The fractions $\mathbb Q$ are classes of pairs $\frac ab$ with $b\ne0$, glued by $ad=bc$, and in them every equation $bx=a$ with $b\ne0$ is solved. The integers sit inside the fractions as $\frac a1$. The fractions are a field.

### What was forced
Each rule of signs, $(-1)(-1)=1$ among them, follows from the laws. Equality of fractions is $ad=bc$, an equivalence relation, with sum $\frac{ad+bc}{bd}$ and product $\frac{ac}{bd}$. Both are well defined because changing a name changes the cross-products by a multiple of $ab'-a'b$. No system obeying the laws has a number with $0\cdot w=1$.

### Order, distance and digits
Multiplying by a negative number reverses order. The absolute value $|a-b|$ is the distance on the line, and $|a+b|\le|a|+|b|$. Between any two fractions lies another. The decimal of a fraction stops or repeats, with a block shorter than the denominator, and a repeating decimal names a fraction if it names a number at all.

### The moves
{sc: extend}: adjoin solutions, decide when two are equal, keep the laws. {sc: glue}: declare things equal and check that every operation respects the declaration.

### Still owed
That a fraction has one lowest name, to *Divisibility and the primes*. The periods of decimals, to *Clock arithmetic*. The meaning of a never-ending decimal, to *The Infinite and the Infinitesimal*. A number whose square is $2$, to *Powers, roots and the irrational*.
:::
