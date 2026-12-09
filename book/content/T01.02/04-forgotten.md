---
title: Two forgotten rooms
---

With equal sides the floor of the last page is a square of side $a+b$, and its rooms can be named without the letters $c$ and $d$.

:::figure
```fig
const a = 150, b = 95, x = 40, y = 34;
return svg(300, 290,
  rect(x, y, a, a, 'red s-ink'), rect(x + a, y, b, a, 'gold s-ink'), rect(x, y + a, a, b, 'gold s-ink'), rect(x + a, y + a, b, b, 'blue s-ink'),
  text(x + a / 2, y + a / 2 + 6, 'a²', { cls: 'it on' }), text(x + a + b / 2, y + a / 2 + 6, 'ab', { cls: 'it' }),
  text(x + a / 2, y + a + b / 2 + 6, 'ab', { cls: 'it' }), text(x + a + b / 2, y + a + b / 2 + 6, 'b²', { cls: 'it on' }),
  text(x + a / 2, y - 10, 'a', { cls: 'it' }), text(x + a + b / 2, y - 10, 'b', { cls: 'it' }),
  text(x - 12, y + a / 2 + 6, 'a', { anchor: 'end', cls: 'it' }), text(x - 12, y + a + b / 2 + 6, 'b', { anchor: 'end', cls: 'it' }));
```
The drawing shows $a$ longer than $b$; nothing in the argument uses that.
:::

A square of side $a$, a square of side $b$, and two rooms each $a$ by $b$:
$$(a+b)^2=a^2+2ab+b^2.$$
The two gold rooms are the ones people forget. Almost everyone, at some point, writes $(a+b)^2=a^2+b^2$, which counts the red room and the blue one and leaves the gold ones out. Refuting it takes a single case: at $a=b=1$ the left side is $2^2=4$ and the right side is $1+1=2$.

Push the wall out by one step, which is the case $b=1$. The square of side $a+1$ is the old square, two strips of length $a$, and a single tile in the corner: $(a+1)^2=a^2+2a+1$. That is a way to square numbers in your head. $51^2$ is $50^2+2\times50+1$, which is $2500+100+1=2601$; and $102^2=10000+400+4=10404$.

Now take away instead of adding. Start with a square of side $a$ and cut a square of side $b$ out of one corner, which can be done when $b\le a$. What is left is an L, and its area is $a^2-b^2$. Try some numbers. For $a=5$ and $b=3$ the L has $25-9=16$ tiles, and $(5+3)(5-3)=8\times2=16$. For $a=7$ and $b=2$ it has $49-4=45$, and $9\times5=45$. For $a=10$ and $b=1$ it has $99$, and $11\times9=99$. In each case the area of the L is the sum of the two sides times their difference. Three cases agree; we know what that is worth. The L has no sides to multiply, and yet a picture of it ought to explain why it behaves as if it had.

:::try P3
**Cut the L.** Prove that $a^2-b^2=(a+b)(a-b)$ when $b\le a$ by cutting the L into two pieces with one straight cut and fitting the pieces together. Use the result to compute $997\times1003$ and $51^2-49^2$ in your head. Then expand $(a-b)(a^2+ab+b^2)$ and use what you find to factor $1000-27$.

:::hint
Cut the L into two rectangles. There are two ways to do it; take the one that leaves one piece as wide as the whole square.
:::
:::hint
With the missing corner at the top right, cut along the line directly under the corner. The lower piece is $a$ wide and $a-b$ tall. The upper piece is $a-b$ wide and $b$ tall. Can the upper one be turned and set beside the lower?
:::
:::hint
Turned a quarter, the upper piece is $b$ wide and $a-b$ tall, which is exactly the height of the lower piece. Set at its right end, it makes a rectangle. What are its sides? For the last part, $a=(a-b)+b$ lets the distributive law turn $(a-b)X$ into $aX$ with something taken away.
:::
:::solution
Remove the corner square of side $b$ from the square of side $a$ and cut under it. The lower piece is a rectangle $a$ wide and $a-b$ tall. The upper piece is $a-b$ wide and $b$ tall; give it a quarter turn and it is $b$ wide and $a-b$ tall, so it fits against the right end of the lower piece. Together they form a rectangle $a+b$ wide and $a-b$ tall. The L and the rectangle are made of the same two pieces, so they hold the same tiles: $a^2-b^2=(a+b)(a-b)$. Nothing in the cutting looked at the values of $a$ and $b$, only at $b\le a$, which is what lets the corner fit.

Then $997\times1003=(1000-3)(1000+3)=1000^2-3^2=1{,}000{,}000-9=999{,}991$, and $51^2-49^2=(51+49)(51-49)=100\times2=200$.

For the cubes, write $X=a^2+ab+b^2$. Since $a=(a-b)+b$, the distributive law gives $aX=(a-b)X+bX$. Now $aX=a^3+a^2b+ab^2$ and $bX=a^2b+ab^2+b^3$, and both contain $Y=a^2b+ab^2$: $aX=a^3+Y$ and $bX=Y+b^3$. So $(a-b)X+Y+b^3=a^3+Y$, and canceling $Y$ leaves $(a-b)X+b^3=a^3$. That says $(a-b)X=a^3-b^3$, that is, $a^3-b^3=(a-b)(a^2+ab+b^2)$. With $a=10$ and $b=3$: $1000-27=(10-3)(100+30+9)=7\times139=973$.
:::
:::taught
A difference of two squares can be turned into a product by cutting an L-shape and moving one piece.
:::
:::
