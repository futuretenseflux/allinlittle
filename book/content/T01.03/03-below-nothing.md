---
title: Below nothing
---

The new numbers need somewhere to stand. Put the whole numbers on a line in their usual order, and say $a<b$ when $b-a$ is a positive whole number. By that rule $-3<2$, because $2-(-3)=2+3=5$, and $-5<-2$, because $(-2)-(-5)=3$. Every opposite lands to the left of $0$, and the farther left, the smaller.

Swap each number with its opposite and the line comes back as itself, turned over like a ruler flipped end for end.

:::figure
```fig
const cx = 260, p = 44, top = 40, bot = 130, X = n => cx + n * p, sg = n => n < 0 ? '−' + (-n) : String(n);
const rule = y => [line(20, y, 500, y, 's-ink'), ...Array.from({ length: 11 }, (_, i) => { const n = i - 5; return [line(X(n), y - 5, X(n), y + 5, 's-ink'), text(X(n), y + 26, sg(n), { cls: 'small' })]; })];
return svg(520, 172,
  line(X(0), 12, X(0), 150, 's-ghost dash'),
  rule(top), rule(bot),
  circle(X(-3), top, 8, 'red'), circle(X(1), top, 8, 'blue'), circle(X(3), bot, 8, 'red'), circle(X(-1), bot, 8, 'blue'),
  text(X(-3), top - 16, 'a', { cls: 'it t-red' }), text(X(1), top - 16, 'b', { cls: 'it t-blue' }),
  text(X(3), bot - 16, '−a', { cls: 'it t-red' }), text(X(-1), bot - 16, '−b', { cls: 'it t-blue' }));
```
The upper line has {red: $a$} left of {blue: $b$}; reflected in 0, the lower line has $-a$ to the right of $-b$.
:::

So if $a<b$ then $-b<-a$: the reflected pair is $(-a)-(-b)=b-a$ apart, and that is positive. Multiplying by $3$ stretches the line and keeps its order. Multiplying by $-3$ stretches and reflects, because $(-3)x=-(3x)$ by the sign rules, and reflection reverses order. The same holds for any negative $c$: if $a<b$, then $ca-cb=c(a-b)=(-c)(b-a)$, a positive number times a positive number, so $cb<ca$. That is why an inequality turns around when you multiply it by a negative number. Without $(-x)(-y)=xy$ the multiplication would not be a reflection at all, only a shuffle.

How far apart are $-3$ and $2$? Count the steps between them, walking from either one: 5. Of the two numbers $a-b$ and $b-a$, one is a whole number (or both are $0$), and that whole number is the distance between $a$ and $b$, written $|a-b|$. The distance from $0$ is the {term: absolute value} $|a|$, which is $a$ when $a\ge0$ and $-a$ otherwise.

Two facts about distance deserve proofs, not tests. The first is $|ab|=|a||b|$. The second is that going by way of a third place is never shorter than going straight, which for sums reads $|a+b|\le|a|+|b|$. A thousand test pairs would settle neither.

:::try P6
**Prove the detour.** Prove $|ab|=|a||b|$ and $|a+b|\le|a|+|b|$ for all integers by checking the sign cases, and say exactly when equality holds in the second. Then deduce $|a-c|\le|a-b|+|b-c|$, and read it as a statement about walking from $a$ to $c$ by way of $b$.

:::hint
$|a|$ is either $a$ or $-a$, depending on a sign. How many sign patterns can the pair $a,b$ have?
:::
:::hint
For the sum, split into two kinds of case: the numbers have the same sign, or they pull in opposite directions and one eats into the other.
:::
:::hint
Take $a\ge0>b$. Then $|a|+|b|=a-b$, and $|a+b|$ is either $a+b$ or $-a-b$; compare each with $a-b$. For the deduction, write $a-c=(a-b)+(b-c)$.
:::
:::solution
For the product, the sign rules give $ab$ the same absolute value in every case. If $a,b\ge0$, then $ab\ge0$ and $|ab|=ab=|a||b|$. If $a\ge0>b$, then $ab=-(a(-b))$ with $a(-b)\ge0$, so $|ab|=a(-b)=|a||b|$; the case $a<0\le b$ is the same with the roles swapped. If $a,b<0$, then $ab=(-a)(-b)\ge0$ and $|ab|=(-a)(-b)=|a||b|$.

For the sum, if $a,b\ge0$ then $|a+b|=a+b=|a|+|b|$, and if $a,b\le0$ then $|a+b|=-a-b=|a|+|b|$. Now let $a\ge0>b$, so $|a|+|b|=a-b$. Either $|a+b|=a+b$, which is less than $a-b$ when $b<0$; or $|a+b|=-a-b$, which is at most $a-b$ because $-a\le a$, with equality only when $a=0$. In every case $|a+b|\le|a|+|b|$, and equality fails exactly when $a$ and $b$ have strictly opposite signs. That is, equality holds exactly when $ab\ge0$. The case $a<0\le b$ is the same with the roles swapped.

Finally $a-c=(a-b)+(b-c)$, so $|a-c|\le|a-b|+|b-c|$, with equality exactly when $(a-b)(b-c)\ge0$, which says that $b$ lies between $a$ and $c$, ends included. Walking from $a$ to $c$ by way of $b$ is never shorter than going straight, and is exactly as long when $b$ is on the way.
:::
:::taught
Distance obeys two rules, and both are proved by sorting the signs.
:::
:::
