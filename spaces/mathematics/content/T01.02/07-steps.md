---
title: Steps that can be walked back
---

To solve an equation is to find the numbers that make its two names name one number. Take $4x+9=x+30$ and think of two heaps of pebbles. On the left lie four bags and nine pebbles, on the right one bag and thirty pebbles, and the heaps are equal. Remove one bag from each heap, and they are still equal. Then remove nine pebbles from each, and again they are equal. The steps are

$$\begin{aligned}4x+9&=x+30\\3x+9&=30\\3x&=21\\x&=7.\end{aligned}$$

Each line follows from the one above because doing the same thing to two names of one number gives two names of one number. Taking the same from both is allowed only when there is enough to take: each side of $4x+9=x+30$ holds at least $x$, whatever $x$ is, and each side of the next holds at least 9, so neither step leaves the whole numbers. The last step is different in kind. It goes from $3x=3\times7$ to $x=7$, and what permits it needs proving.

Suppose $x$ and $7$ are different numbers. Then one of them is the smaller, say $x<7$. Multiplying by a nonzero number keeps order, as the first chapter showed, so $3x<3\times7$, and $3x$ is not $3\times7$. Had $7<x$ we would reach the same disagreement the other way round. This is {term: cancellation for multiplication}: if $cx=cy$ and $c$ is not 0, then $x=y$. The condition on $c$ is not decoration. Since $0\times3=0\times5$, an equation $0\cdot x=0\cdot y$ holds for any $x$ and $y$ at all, and canceling the 0 would assert $3=5$.

What has the chain of lines established? Read downward, each line says: if $x$ solves the one before, it solves this one. So a solution of the first equation must be 7. That does not show that 7 is a solution; the argument so far leaves open that there are none. A step is a {term: reversible step} when the line below also gives back the line above. Here every step can be walked back: add the nine pebbles, then the bag, and multiply by 3 where the third line asks. Reading upward, $x=7$ gives $3x=21$, then $3x+9=30$, then $4x+9=x+30$, so 7 solves the first equation, and nothing else does. The solutions of an equation do not change under reversible steps. Substituting 7 is still worth doing, and not only as a courtesy, because arithmetic slips are not logic: $4\times7+9=37$, and $7+30=37$.

Taking away is undone by adding back, by cancellation for addition, and multiplying by a nonzero number is undone by canceling it. Not every step is as safe. Squaring both sides, or multiplying both sides by an expression that holds the unknown, has to be examined before it is trusted. A famous argument arrives at $2=1$ by steps that all look reversible, and one is not. It is short, and the fault is on one line.

:::try P5
**Find the crime.** Here is a proof that $2=1$. Let $a=b$. Then $a^2=ab$, so $a^2-b^2=ab-b^2$, so $(a+b)(a-b)=b(a-b)$, so $a+b=b$, so $2b=b$, so $2=1$. Find the line that fails, and say what fact was used that is not true. Then explain why multiplying both sides of $x=2$ by $x$ produces an equation with a solution that $x=2$ does not have.

:::hint
Choose a number, say $a=b=3$, and work out each line of the argument with that number in place. Write down what each side comes to.
:::
:::hint
Each line follows from the one before except one, which is false even though the previous line is true. Find the first line where the two sides of the equals sign differ.
:::
:::hint
The step from $(a+b)(a-b)=b(a-b)$ to $a+b=b$ removes a common factor. Ask what number that factor is when $a=b$, and what cancellation for multiplication requires of it.
:::
:::solution
With $a=b=3$ the lines read $9=9$, $0=0$, $6\times0=3\times0$, and then $6=3$. The first false line is $a+b=b$, and the line before it, $(a+b)(a-b)=b(a-b)$, is true: the fault is the step between them, which cancels $a-b$. Since $a=b$, the factor $a-b$ is 0, and cancellation for multiplication requires a factor that is not 0. Both sides of line three are 0 and they are equal for the wrong reason: 0 times anything is 0. (The last step, $2b=b$ to $2=1$, would also cancel a 0, if $b$ were 0, and if $b$ is not 0 the crime has been committed already.)

Multiplying $x=2$ by $x$ gives $x\cdot x=2x$. This is true for $x=2$, and also for $x=0$, where both sides are 0. The step from $x=2$ to $x\cdot x=2x$ cannot be walked back, because going back is canceling $x$, which is not allowed at $x=0$. The new equation has an extra solution.
:::
:::taught
A step is safe when it can be walked back, and canceling a factor is walking back a multiplication, which fails when the factor is 0.
:::
:::
