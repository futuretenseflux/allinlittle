---
title: Points on one line
---

Multiplying across is necessary, and it is also enough. Suppose $ad=bc$ and that $x=\frac ab$, so $bx=a$. Then $b(dx)=d(bx)=da=bc$, and canceling $b$ gives $dx=c$. So $x$ solves the equation that $\frac cd$ was adjoined to solve; and an equation has one solution. Therefore $\frac ab=\frac cd$ exactly when $ad=bc$, and the equations force the rule in both directions.

Here is the rule as a picture. Mark the points of a lattice, $b$ steps across and $a$ steps up, and let the point $(b,a)$ stand for the equation $bx=a$. A number $x$ solves that equation when $a=xb$, which is the line through the origin that rises $x$ for each step across. Every equation with the same solution lies on that line, and every point of the line is such an equation. The test $ad=bc$ says that $(b,a)$ and $(d,c)$ lie on one line through the origin.

:::widget rays a=2 b=3
Drag the ring, or the numbers in the sentence. Before you do, predict how many names $\frac34$ has in this window. The gold ring marks the name nearest the origin.
:::

So the numbers correspond to the lines, and each lattice point is only one of a line's names. Declaring the points on one line to be one number is a declaration, and a declaration is only as good as its behavior. First check that it behaves like equality. Each fraction equals itself, since $ab=ba$. If $ad=bc$ then $cb=da$, so equality runs both ways. The third property is the delicate one. Suppose $\frac ab=\frac cd$ and $\frac cd=\frac ef$, so $ad=bc$ and $cf=de$. Multiply the first by $f$ and the second by $b$: $adf=bcf$ and $bcf=bde$. Hence $(af)d=(be)d$, and canceling $d$ gives $af=be$.

That last step is where denominators earn their restriction. Let a denominator be $0$ and the test collapses everything: $a\cdot0=b\cdot0$, so every $\frac ab$ would equal $\frac00$, and $\frac12=\frac00=\frac34$ would follow. A relation that is reflexive, symmetric and transitive in this way is an {term: equivalence relation}, and it cuts the pairs into classes with no overlaps, one class for each number.

The operations are no longer in doubt, because the defining equations dictate them. Let $x=\frac ab$ and $y=\frac cd$, so $bx=a$ and $dy=c$. Then $(bd)(xy)=(bx)(dy)=ac$, so $xy$ solves $(bd)z=ac$, and
$$\frac ab\cdot\frac cd=\frac{ac}{bd}.$$
Likewise $(bd)(x+y)=d(bx)+b(dy)=ad+bc$, so
$$\frac ab+\frac cd=\frac{ad+bc}{bd}.$$
Neither formula was chosen. Both are the only values the laws leave open, and $bd\ne0$ because neither $b$ nor $d$ is $0$.

There is a gap in all this. Each formula was computed from one particular pair of names. Someone else, holding the same two numbers but calling the first of them $\frac46$ rather than $\frac23$, will compute with different symbols. Will they land on the same number? If a rule gives different answers for different names of the same numbers, it is a rule about names, and not about numbers at all.

:::try P4
**Check the rule.** Prove that addition of fractions is well defined: if $\frac ab=\frac{a'}{b'}$, then $\frac ab+\frac cd=\frac{a'}{b'}+\frac cd$. Then take the student's sum, $\frac ab\oplus\frac cd=\frac{a+c}{b+d}$, which adds tops and bottoms, and show that it gives different answers for $\frac12\oplus\frac13$ and $\frac24\oplus\frac13$, so it is not an operation on fractions at all.

:::hint
By the formula the two sums are $\frac{ad+bc}{bd}$ and $\frac{a'd+b'c}{b'd}$. Which test would show them equal?
:::
:::hint
Cross-multiply: you must show $(ad+bc)(b'd)=(bd)(a'd+b'c)$, using only $ab'=a'b$.
:::
:::hint
Expand both sides. The terms with $c$ are identical; what remains of the difference is a multiple of $ab'-a'b$.
:::
:::solution
The hypothesis $\frac ab=\frac{a'}{b'}$ means $ab'=a'b$. We must show $\frac{ad+bc}{bd}=\frac{a'd+b'c}{b'd}$, that is, $(ad+bc)(b'd)=(bd)(a'd+b'c)$. The left side is $ab'd^2+bb'cd$; the right side is $a'bd^2+bb'cd$. Their difference is $d^2(ab'-a'b)=0$. So the sums are equal fractions.

For the student's sum, $\frac12\oplus\frac13=\frac25$, while $\frac24\oplus\frac13=\frac37$. Since $\frac12=\frac24$, these should be equal. But $2\cdot7=14$ and $5\cdot3=15$, so $\frac25\ne\frac37$. One pair of numbers has produced two answers, so $\oplus$ is a rule about pairs of whole numbers, not about fractions.
:::
:::taught
An operation defined through names is an operation on numbers only if changing a name cannot change the answer.
:::
:::
