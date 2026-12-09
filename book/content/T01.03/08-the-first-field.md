---
title: The first field
---

With the names glued we can treat the fractions as numbers in their own right. Together they are written $\mathbb Q$, for quotient. The integers sit inside as the numbers $\frac a1$, since $\frac a1+\frac c1=\frac{a+c}1$ and $\frac a1\cdot\frac c1=\frac{ac}1$. The laws survive. To check one, write both sides with the sum and product rules and cross-multiply; each check comes down to the same law for integers, and the distributive law, the longest, holds no surprise. That completes the checks the move asks for.

Something has been gained that the integers lacked. When $\frac ab\ne0$, that is, when $a\ne0$, the number $\frac ba$ exists, and $\frac ab\cdot\frac ba=\frac{ab}{ba}=1$. Every nonzero number has a reciprocal, so every equation $px=q$ with $p\ne0$ has the solution $q\cdot\frac1p$. A number system in which addition, subtraction, multiplication and division by anything except zero all work, and obey the laws, is called a {term: field}. The integers are not one, since 2 has no reciprocal among them. The fractions are the first field in this book, and later chapters will meet others of very different kinds.

One number is left out, and the exclusion has been taken on trust since the page where fractions began. The equation $0\cdot x=1$ has no solution among the fractions, which is exactly the situation that {sc: extend} was made for. So extend: adjoin a number $w$ with $0\cdot w=1$.

:::try P3
**Suppose someone insists.** Let someone extend $\mathbb Q$ by a number $w$ with $0\cdot w=1$ and insist that the laws still hold. Prove that then $1=0$, and that every number equals $0$.

:::hint
On the first page of this chapter you proved that $a\cdot0=0$ for every $a$, using only the laws. Does that proof care whether $a$ is old or new?
:::
:::hint
Write $1$ as $0\cdot w$ and ask what $0\cdot w$ is.
:::
:::hint
So $1=0$. For any number $a$, write $a=a\cdot1$ and replace $1$.
:::
:::solution
The proof that $a\cdot0=0$ used only the distributive law, the identity law for $0$ and the addition of an opposite to both sides; it holds for every number of any system obeying the laws, and so for $w$. Hence $0\cdot w=w\cdot0=0$. But $0\cdot w=1$ by assumption, so $1=0$. Then for any number $a$, $a=a\cdot1=a\cdot0=0$. Every number is $0$, and the enlarged system has exactly one number in it.
:::
:::taught
Division by zero is not forbidden by custom: in any system obeying the laws it cannot be done, because it would leave only one number.
:::
:::

Back to the ordinary fractions. Each has a name with a positive denominator, since $\frac a{-b}=\frac{-a}b$ by the test. Among all such names choose one with the smallest denominator. If its numerator and denominator shared a factor $m>1$, dividing both by $m$ would give an equal name with a smaller denominator, which is impossible. So that name is in {term: lowest terms}: a name with no common factor to remove, which on the lattice is the point nearest the origin on its line. It exists because a positive whole number cannot shrink forever. That it is the only such name is true, but the proof needs the theory of factors, and has to wait for the next chapter.

Letters, as you met them, stand for numbers of any system obeying the laws. So every rule above holds for fractions whose tops and bottoms contain letters, with one proviso: no denominator may be $0$. The equation $\frac1x+\frac1{x+2}=\frac{2x+2}{x(x+2)}$ is a statement about numbers. It holds for every $x$ except $0$ and $-2$, where one side does not exist, and it must never be read at those two points.

:::try P8
**Find the crime.** Simplify $\frac1x-\frac1{x+1}$ and $\frac{x^2-1}{x-1}$, stating for which $x$ each step is valid. Solve $\frac{x+1}{x-2}=3$. Then explain what is wrong with this argument: "$\frac{x^2-1}{x-1}=x+1$, and so at $x=1$ both sides equal $2$."

:::hint
Use the sum rule with the common denominator, and factor $x^2-1$ by the difference of squares.
:::
:::hint
Write down first which values of $x$ make a denominator $0$. Those values are excluded from every line that follows.
:::
:::hint
For the equation, multiply both sides by $x-2$, which you may do only when $x\ne2$, and check the answer in the original.
:::
:::solution
First, $\frac1x-\frac1{x+1}=\frac{(x+1)-x}{x(x+1)}=\frac1{x(x+1)}$, valid for $x\ne0,-1$.

Second, $x^2-1=(x-1)(x+1)$, and canceling $x-1$ is allowed when $x-1\ne0$, so $\frac{x^2-1}{x-1}=x+1$ for $x\ne1$.

Third, for $x\ne2$ the equation becomes $x+1=3(x-2)$, so $7=2x$ and $x=\frac72$. Check: $\frac{9/2}{3/2}=3$, and $\frac72\ne2$.

The argument fails at $x=1$. The identity was proved by canceling $x-1$, which is a step available only when $x-1\ne0$, so it says nothing about $x=1$. There the left side is $\frac00$, which is not a number at all, by the problem above; only the right side equals $2$.
:::
:::taught
An identity between fractions with letters holds only where every denominator on the way is nonzero, and a canceled factor is a denominator.
:::
:::
