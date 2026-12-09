---
title: Reading the picture backwards
---

The cut of the last problem, made at sizes you choose. The square has its corner of side $b$ missing, and the cut runs directly under that corner. Before you press anything, say which of the two pieces will be turned, and what the rectangle will be called.

:::widget ell a=7 b=3
The red piece stays where it is; the gold one turns and slides into place. The dashed square is the corner that was cut away.
:::

:::line
In one line: cut the L under its missing corner, turn the upper piece, and it is a rectangle with sides $a+b$ and $a-b$.
:::

Read from right to left, $a^2-b^2=(a+b)(a-b)$ turns a product into a difference, which is how $997\times1003$ becomes $1000^2-3^2$. Two numbers that sit evenly either side of a round one multiply to a square less than the round number's: $998\times1002$ is $1000^2-2^2$, and $48\times52$ is $50^2-2^2$.

Read from left to right, it turns a difference into a product, and the same can be done to expressions that have no L in them. To {term: factor} an expression is to write it as a product. Take $x^2+7x+12$ and treat each term as a tile. There is {red: one big square}, $x$ by $x$, where $x$ is whatever length you like. There are {gold: seven strips}, each $x$ by 1, and {blue: twelve small squares}, each 1 by 1. Can all of them be laid together without gaps to make one rectangle?

:::figure
```fig
const u = 28, X = 148, x = 44, y = 34;
const strips = [], units = [];
for (let i = 0; i < 3; i++) strips.push(rect(x + X + i * u, y, u, X, 'gold s-ink'));
for (let j = 0; j < 4; j++) strips.push(rect(x, y + X + j * u, X, u, 'gold s-ink'));
for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) units.push(rect(x + X + i * u, y + X + j * u, u, u, 'blue s-ink'));
return svg(300, 300, rect(x, y, X, X, 'red s-ink'), strips, units,
  text(x + X / 2, y + X / 2 + 6, 'x²', { cls: 'it on' }),
  text(x + X / 2, y - 10, 'x', { cls: 'it' }), text(x + X + 1.5 * u, y - 10, '3'),
  text(x - 12, y + X / 2 + 6, 'x', { anchor: 'end', cls: 'it' }), text(x - 12, y + X + 2 * u + 6, '4', { anchor: 'end' }));
```
The rod $x$ is drawn with an arbitrary length; the strips are $x$ by 1.
:::

They can, if the strips are split into two groups and the small squares fill the corner. A group of 3 strips beside the big square and a group of 4 beneath it leave a corner exactly 3 wide and 4 tall, which holds $3\times4=12$ small squares and no others. So the seven strips were split as $3+4$, and the twelve squares as $3\times4$. The sides of the rectangle are $x+3$ and $x+4$:

$$x^2+7x+12=(x+3)(x+4).$$

Factoring is a search for such a rectangle. You need two numbers whose sum is the number of strips and whose product is the number of small squares. For 12 the pairs are $1\times12$, $2\times6$ and $3\times4$, and only the last has sum 7. For $x^2+5x+7$ there is no rectangle: the only pair with product 7 is $1$ and $7$, and its sum is 8.

:::try P4
**Compute, guess, prove.** Work out $n(n+1)(n+2)(n+3)+1$ for $n=1,2,3,4$. Say what kind of number comes out each time, guess a formula in terms of $n$, and prove it by expanding.

:::hint
Take the square root of each of the four results, and write them in a row. Look at the gaps between neighbors.
:::
:::hint
The roots are 5, 11, 19, 29, and the gaps are 6, 8, 10. Try $n^2+3n+1$. To prove a guess like this you must multiply out the product on the left without the answer in front of you; do the outer pair of factors first, and the inner pair next.
:::
:::hint
The outer pair is $n(n+3)=n^2+3n$. Expand the inner pair, $(n+1)(n+2)$, and compare. The two answers differ by a small number.
:::
:::solution
The four values are $1\cdot2\cdot3\cdot4+1=25$, then $121$, $361$ and $841$. They are the squares of 5, 11, 19 and 29, and these are the values of $n^2+3n+1$ at $n=1,2,3,4$. So the guess is $n(n+1)(n+2)(n+3)+1=(n^2+3n+1)^2$.

To prove it, multiply the outer pair and the inner pair of factors first: $n(n+3)=n^2+3n$ and $(n+1)(n+2)=n^2+3n+2$. Write $m$ for $n^2+3n$. The product plus 1 is $m(m+2)+1=m^2+2m+1$, and by the square of a sum with $a=m$ and $b=1$ this is $(m+1)^2$. That is $(n^2+3n+1)^2$.
:::
:::taught
To find a hidden square, group the factors until the same expression appears twice.
:::
:::
