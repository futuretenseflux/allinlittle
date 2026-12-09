---
title: Digits that come round
---

The fraction $\frac7{16}$ that the last page's problem found is $0.4375$, which says $\frac4{10}+\frac3{100}+\frac7{1000}+\frac5{10000}=\frac{4375}{10000}$. A decimal is a fraction with a power of ten for denominator, written by place value as column sums were, with each place to the right of the point a tenth of the one before. Its two neighbors are less obliging: $\frac37=0.428571428571\ldots$ and $\frac49=0.444\ldots$, and neither stops.

Could they? A decimal that stops is a fraction $\frac n{10^k}$. If $\frac13$ were one, then $10^k=3n$. But $10^k$ is one more than a number written with $k$ nines, so it leaves remainder $1$ on division by $3$, as in the digit-sum test of the first chapter. No decimal that stops equals $\frac13$. The digits must go on, and what they do is the matter at hand.

Divide $a$ by $b$ digit by digit. Keep a remainder $r$, which begins as what is left of $a$ after the whole part. At each step, multiply $r$ by $10$; the next digit is the number of times $b$ goes into $10r$, and the new remainder is what is left over. The next step depends on nothing but the current remainder. Now count. A remainder after dividing by $b$ is one of $0,1,\dots,b-1$, so there are only $b$ possibilities. Within $b$ steps either the remainder is $0$, and the decimal stops, or some remainder appears a second time. From that moment the digits are bound to repeat, in a loop, forever. And the loop cannot contain $0$, which would end it, so it holds at most $b-1$ remainders: the repeating block is shorter than the denominator.

:::widget longdiv a=1 b=7
The path begins at the first remainder. Before you touch it, predict the length of the repeating block for $\frac1{13}$, for $\frac1{17}$ and for $\frac1{22}$; the count above allows at most 12, 16 and 21. Then press the denominators. A {blue: lead-in} is the stretch walked once, and the {red: loop} is walked forever.
:::

Some denominators use every remainder they are allowed, and some use few. Why a given denominator does either is a question about what happens to remainders under repeated multiplication by 10, and the chapter on *Clock arithmetic* is where it gets an answer.

The question can be turned around. Take $x=0.272727\ldots$, written $0.\overline{27}$ with a bar over the block that repeats. Moving the point two places multiplies by $100$, and $100x$ has the same tail as $x$, so $100x-x=27$ and $99x=27$. If $x$ is a number at all, it is $\frac{27}{99}=\frac3{11}$, and dividing $3$ by $11$ does produce $0.2727\ldots$. The two directions agree: a fraction has a repeating or stopping decimal, and a repeating decimal names a fraction.

A caution comes with that "if". A string of infinitely many digits is, so far, only notation, and so far the subtraction was legitimate only for numbers we know to exist. What a never-ending decimal means, and why it names a number, is a question about limits, and it is taken up in the book called *The Infinite and the Infinitesimal*. Run the same trick on $0.999\ldots$ and see what it says, then keep the answer for that book.

:::try P9
**Carry it out.** Write $\frac3{22}$ and $\frac17$ as decimals by long division, and explain why each must eventually repeat, with a period less than the denominator. Then convert $0.1\overline{36}$ to a fraction in lowest terms.

:::hint
Keep a list of the remainders as you go. What tells you the digits have started to repeat?
:::
:::hint
The block $\overline{36}$ is preceded by one digit that does not repeat. Multiply $x$ by a power of ten that puts the point just before the block, and by another that puts it just after the first block.
:::
:::hint
If $x=0.1\overline{36}$, then $10x=1.\overline{36}$ and $1000x=136.\overline{36}$. Subtract.
:::
:::solution
For $\frac3{22}$ the remainders run $3,8,14,8,\dots$ with digits $1,3,6,3,\dots$; the remainder $8$ has come back, so the decimal is $0.1\overline{36}$, one lead-in digit and a block of two. For $\frac17$ the remainders are $1,3,2,6,4,5,1$ with digits $1,4,2,8,5,7$, so $\frac17=0.\overline{142857}$, a block of six.

Each must repeat because the next remainder depends only on the present one and there are only $22$, respectively $7$, possible values: some remainder must occur twice within that many steps, or the remainder $0$ occurs and the decimal stops. A repeating block cannot contain $0$, which would end the digits, so it passes through at most $21$, respectively $6$, nonzero remainders and its length is less than the denominator.

For $x=0.1\overline{36}$, $1000x-10x=136.\overline{36}-1.\overline{36}=135$, so $990x=135$ and $x=\frac{135}{990}=\frac3{22}$ in lowest terms, dividing top and bottom by $45$. It is the fraction we began with, as it had to be.
:::
:::taught
A fraction's decimal is decided by its remainders, and a finite supply of remainders forces the digits to repeat.
:::
:::
