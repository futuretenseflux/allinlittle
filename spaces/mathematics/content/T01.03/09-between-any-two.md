---
title: Between any two
---

A system that contained a number $w$ with $0\cdot w=1$ would contain nothing else: $0\cdot w=0$ would make $1=0$, and then $a=a\cdot1=a\cdot0=0$ for every $a$. So leaving $0$ out of the denominators costs nothing. There was never a number there to be had.

The fractions need places to stand. For positive denominators, say $\frac ab<\frac cd$ when $ad<bc$, which is the test for equality with the sign changed. Is $\frac58$ less than $\frac7{11}$? Compare $5\cdot11=55$ with $8\cdot7=56$: yes, by one. The verdict does not depend on names. If $\frac{a'}{b'}$ is another name for $\frac ab$ with $b'>0$, multiply $ad<bc$ by $b'$ to get $ab'd<bb'c$, replace $ab'$ by $a'b$, and cancel the positive number $b$ to reach $a'd<b'c$.

Lay the fractions between $0$ and $1$ on a line. Begin with denominator $1$, which gives only the ends. Allow denominator $2$ and $\frac12$ appears; denominator $3$ brings $\frac13$ and $\frac23$. Each fraction is drawn once, under its smallest denominator.

:::widget line
Before you press anything, say how many different numbers between 0 and 1 have a denominator at most 5. Then drag the largest denominator. The newest ticks are red, and the larger the denominator, the shorter the tick.
:::

By denominator 24 the ticks crowd so closely that the eye finds almost no room between them. There is room for more, everywhere. Between any two fractions $x<y$ lies another. Add $x$ to both sides of $x<y$ and $y$ to both sides of $x<y$ to get $2x<x+y<2y$. Halving keeps order, so $x<\frac{x+y}2<y$. The average of two fractions is a fraction between them, whatever the two are. There is therefore no smallest positive fraction either, since halving any of them gives a smaller one.

Averages are wasteful. Between $\frac13$ and $\frac12$ the average has denominator $12$, for a gap whose ends have denominators $3$ and $2$, and averaging again only makes the denominators grow. Is there a cheaper fraction in the gap? You already own a candidate. The student's sum, which failed so badly as an operation on numbers, was never going to be an operation on numbers, but it is a recipe that takes two names and writes down a fraction. Where does that fraction fall?

:::try P5
**Put the failure to work.** Prove that if $\frac ab<\frac cd$ with positive denominators, then the student's sum $\frac{a+c}{b+d}$ lies strictly between them. Then find the fraction with the smallest denominator strictly between $\frac13$ and $\frac12$, and between $\frac37$ and $\frac49$.

:::hint
Compare $\frac{a+c}{b+d}$ with $\frac ab$ by cross-multiplying, then with $\frac cd$. What inequality are you left with each time?
:::
:::hint
$\frac ab<\frac{a+c}{b+d}$ means $a(b+d)<b(a+c)$. Cancel the common term.
:::
:::hint
For the smallest denominator: if $\frac13<\frac pq<\frac12$ with whole numbers, then $3p-q$ and $q-2p$ are positive whole numbers. Write $q$ in terms of them.
:::
:::solution
Cross-multiplying, $\frac ab<\frac{a+c}{b+d}$ means $a(b+d)<b(a+c)$, that is, $ab+ad<ab+bc$, that is, $ad<bc$, which is the hypothesis. Likewise $\frac{a+c}{b+d}<\frac cd$ means $(a+c)d<c(b+d)$, that is, $ad<bc$ again. So the student's sum lies strictly between.

Between $\frac13$ and $\frac12$ it gives $\frac25$. Nothing with a smaller denominator lies between. If $\frac13<\frac pq<\frac12$ then $3p-q\ge1$ and $q-2p\ge1$, since they are positive whole numbers. And $q=2(3p-q)+3(q-2p)\ge2+3=5$. So $\frac25$ has the smallest denominator possible.

Between $\frac37$ and $\frac49$ the sum gives $\frac7{16}$. If $\frac37<\frac pq<\frac49$ then $7p-3q\ge1$ and $4q-9p\ge1$, and $q=9(7p-3q)+7(4q-9p)\ge9+7=16$. So no fraction with denominator below 16 fits, and $\frac7{16}$ is the one.
:::
:::taught
A rule that is not an operation on numbers can still be a method for finding one.
:::
:::
