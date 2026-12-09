---
title: Well defined
---

Changing a name leaves a sum alone.

:::line
In one line: expand both candidate answers; they differ by a multiple of $ab'-a'b$, which equal names make zero.
:::

The candidates $\frac{ad+bc}{bd}$ and $\frac{a'd+b'c}{b'd}$ agree when their cross-products agree, and those differ by $d^2(ab'-a'b)$. By symmetry the second fraction can change its name as freely as the first. Products behave the same way: the cross-products of $\frac{ac}{bd}$ and $\frac{a'c}{b'd}$ differ by $cd(ab'-a'b)$. Opposites and reciprocals follow, because $-\frac ab=\frac{-a}b$, and $\frac cd\cdot\frac dc=\frac{cd}{dc}=1$ whenever $c\ne0$.

So the arithmetic of fractions is arithmetic of numbers, where each number is a whole class of names, and nobody can tell from a sum which names went into it. The student's rule from the last page fails this very test: one pair of numbers, two answers. It is not a silly rule. One hit in two tries, plus one hit in three, makes two hits in five tries, which is exactly how records combine. But a record is a pair in which the denominator matters, and a number is a class of pairs in which it does not.

The move at work here is {sc: glue}, the partner of {sc: extend}. An enlargement tends to produce more names than numbers. Gluing removes the surplus, and it asks a price: every operation you intend to keep must be checked against every change of name.

:::move "glue"
*Declare some things equal, then check that everything you care about respects the declaration.* Reach for it when a construction yields several names for what should be one thing. State the equivalence relation, take the classes, and prove for each operation that a change of name within a class cannot change the answer.
:::

The two moves are strong enough to build what was demanded earlier. At the start we asked for integers by contract. The same moves can produce them from the whole numbers alone, with nothing postulated, and it is the best test of whether the two moves are understood. It is a harder problem than the others and nothing later depends on it, so leave it if the page is tiring and come back.

:::try P11
**For later.** Build $\mathbb Z$ from the whole numbers by gluing. A pair $(a,b)$ of whole numbers stands for the number we hope to call "$a$ minus $b$", and $(a,b)$ is glued to $(c,d)$ when $a+d=b+c$. Check that this is an equivalence relation. Define addition and multiplication by $(a,b)+(c,d)=(a+c,b+d)$ and $(a,b)(c,d)=(ac+bd,ad+bc)$. Prove that multiplication is well defined, and check that $(0,1)(0,1)$ is glued to $(1,0)$.

:::hint
Why should $(3,1)$ and $(5,3)$ be glued? What does each stand for?
:::
:::hint
The check of transitivity needs a whole number to be canceled from both sides of an equation. Whole numbers allow that.
:::
:::hint
If $(a,b)\sim(a',b')$, so $a+b'=b+a'$, show that $(ac+bd)+(a'd+b'c)=(ad+bc)+(a'c+b'd)$ by collecting the terms in $c$ and in $d$.
:::
:::solution
Write $(a,b)\sim(c,d)$ for $a+d=b+c$. Reflexive: $a+b=b+a$. Symmetric: if $a+d=b+c$ then $c+b=d+a$. Transitive: from $a+d=b+c$ and $c+f=d+e$, add to get $a+d+c+f=b+c+d+e$; cancel $c+d$ from both sides to get $a+f=b+e$, so $(a,b)\sim(e,f)$.

Addition is well defined: if $a+b'=b+a'$, then $(a+c)+(b'+d)=(b+d)+(a'+c)$, by adding $c+d$ to both sides, so $(a+c,b+d)\sim(a'+c,b'+d)$; the second slot is the same by commutativity.

For multiplication, let $a+b'=b+a'$; call this number $s$. We need $(ac+bd)+(a'd+b'c)=(ad+bc)+(a'c+b'd)$. The left side is $c(a+b')+d(b+a')=cs+ds$, and the right side is $d(a+b')+c(b+a')=ds+cs$. They agree, so the product of $(a,b)$ and $(c,d)$ is glued to the product of $(a',b')$ and $(c,d)$, and the second slot follows because the formula is symmetric in the two pairs.

Finally $(0,1)(0,1)=(0\cdot0+1\cdot1,\ 0\cdot1+1\cdot0)=(1,0)$. Here $(1,0)$ is the whole number $1$, and $(0,1)$ is $-1$, because $(1,0)+(0,1)=(1,1)\sim(0,0)$. So $(-1)(-1)=1$ has fallen out of the construction.
:::
:::taught
The integers can be built by gluing pairs of whole numbers, and the rule of signs then comes out of the construction without being demanded.
:::
:::
