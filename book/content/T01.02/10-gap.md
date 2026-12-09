---
title: Looking at the gap
---

The answers to the last problem are these. The solutions of $3x+4<25$ and $2x>5$ are 3, 4, 5 and 6. Two strict inequalities may be added, and may be multiplied, and the result is again strict. And squaring is a step that can be walked back for whole numbers: $a<b$ exactly when $a^2<b^2$, so $a<b$ may be settled by comparing squares, which is sometimes the easier road.

An inequality between whole numbers is a statement about a gap. To say $a\le b$ is to say that $b=a+g$ for some whole number $g$, and to prove it is to produce $g$. For $(n+1)^2\ge n^2+2n$ the gap is visible at once: the square is $n^2+2n+1$, and the gap is 1.

Try $a^2+b^2$ against $2ab$: the red and blue rooms of the big floor against its two gold rooms. For $a=5$ and $b=3$ they are $34$ and $30$. For $a=b=4$ they are $32$ and $32$. For $a=6$ and $b=0$ they are $36$ and $0$. The first is at least the second each time, and the gaps are 4, 0 and 36. Look at those three numbers before reading on.

A pattern about every pair of whole numbers cannot rest on three pairs. But letters shorten arguments as well as find them, and the first chapter has two that took a page each: the digit-sum test for 9, and the staircase. Begin with those.

:::try P8
**Before you turn the page.** Go back to the first chapter. Check that $100a+10b+c=9(11a+b)+(a+b+c)$, and say what it shows about a three-digit number with digits $a$, $b$, $c$. Then write the staircase sum as $2(1+2+\dots+n)=n(n+1)$, and say why the left side is that. Last, prove that $a^2+b^2\ge2ab$ for whole numbers $a$ and $b$, and say when equality holds.

:::hint
Expand $9(11a+b)$, then add $a+b+c$. For the staircase, write the sum twice, the second time in the reverse order, and add the two rows term by term.
:::
:::hint
For the inequality, one of $a$ and $b$ is at least the other, and the claim is symmetric, so say that $b\le a$ and write $a=b+d$. The gap should turn out to be a familiar room.
:::
:::hint
With $a=b+d$, expand $a^2+b^2$ and $2ab$ separately using the square of a sum. Compare the two results: they share a part, and the rest of the first is $d^2$.
:::
:::solution
$9(11a+b)=99a+9b$, and adding $a+b+c$ gives $100a+10b+c$. So a three-digit number is a multiple of 9 plus the sum of its digits, and divides by 9 with the same remainder as that sum has.

Write $1+2+\dots+n$ and, under it, $n+\dots+2+1$. Each column adds to $n+1$, and there are $n$ columns, so the two rows together hold $n(n+1)$, and each row holds half. Hence $2(1+\dots+n)=n(n+1)$.

Suppose $b\le a$ and let $d=a-b$, so $a=b+d$. Then $a^2+b^2=(b+d)^2+b^2=2b^2+2bd+d^2$, and $2ab=2b(b+d)=2b^2+2bd$. So $a^2+b^2=2ab+d^2$. The gap is the square $d^2$, so $a^2+b^2\ge2ab$. Equality holds exactly when $d^2=0$, that is $d=0$, that is $a=b$. If $a<b$ swap the roles of the letters.
:::
:::taught
To show that one number is at least another, find the gap; if the gap is a square, there is no more to do.
:::
:::
