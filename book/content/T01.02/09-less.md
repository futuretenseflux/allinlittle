---
title: Less than
---

Seven cows. A son of 12 and a mother of 36. A rectangle 7 by 13. Each passed its check against the story as well as against its equation. The formula showed what the rectangle needs: $w$ is half of $P-2l$, so a perimeter that is an odd number cannot be the perimeter of any rectangle with whole sides, and if $2l$ exceeds $P$ the rectangle does not exist.

Stories often say less than they say here. A bus holds at most 40 people; a shop must sell fewer than 25 loaves before noon. Such a story gives a range, and its translation is an inequality. The last chapter defined $a<b$ to mean that $b$ is $a$ plus some nonzero whole number, and $a\le b$ to mean $a<b$ or $a=b$, and proved two rules: adding the same number to both sides keeps order, and so does multiplying by a nonzero number. A third follows at once from the definition. If $a<b$ and $b<c$ then $b=a+p$ and $c=b+q$ with $p$ and $q$ not 0, so $c=a+(p+q)$ and $p+q$ is not 0; that is, $a<c$.

These steps can also be walked back, which is what makes them usable. Suppose $a+c<b+c$ and suppose $a<b$ failed. Then $b\le a$, so $b+c\le a+c$, which contradicts the assumption; so $a<b$. In the same way, if $ac<bc$ with $c$ not 0, then $a<b$. And so the same steps that solved equations will solve inequalities. Take $5x+3<40$. Taking 3 from both sides gives $5x<37$. Now there is nothing to cancel, because 37 is not a multiple of 5, and we have to look. Since $5\times7=35<37$ and $5\times8=40$, which is not less than 37, we can say the following. If $x\ge8$ then $5x\ge40$, by multiplying $8\le x$ by 5, and the inequality fails. So $x\le7$. And if $x\le7$ then $5x\le35<37$, and the inequality holds. The solutions are the eight numbers $0,1,\dots,7$. An equation has one answer or a few; an inequality generally has a crowd.

The rules were stated for one number added to both sides, or one number multiplying both. How far do they reach when two inequalities are combined, one added to the other, or one multiplied by the other? And is squaring one of the steps that can be walked back?

:::try P7
**Before you turn the page.** Find all whole numbers $x$ with $3x+4<25$ and $2x>5$. Prove that if $a<b$ and $c<d$ then $a+c<b+d$ and $ac<bd$. Prove that for whole numbers $a<b$ exactly when $a^2<b^2$.

:::hint
For the first part, handle the two conditions separately, as for $5x+3<40$. Find the largest $x$ with $3x+4<25$ and the smallest with $2x>5$.
:::
:::hint
For sums, change one side at a time: from $a+c$ to $b+c$ and then to $b+d$, and join the two steps with the third rule. For products, do the same, but first ask what happens if $c$ is 0, and whether $b$ can be 0.
:::
:::hint
For $a<b\Rightarrow a^2<b^2$ use the product rule with $c=a$ and $d=b$. For the other direction, assume $a^2<b^2$ and suppose $a<b$ fails. Then $b\le a$; what does the product rule say about $b^2$ and $a^2$?
:::
:::solution
$3x+4<25$ gives $3x<21$. If $x\ge7$ then $3x\ge21$, so $x\le6$; and $x\le6$ gives $3x\le18<21$. $2x>5$ fails at $x=0,1,2$, for $2x\le4$, and holds from $x=3$ on, since $2x\ge6$. The solutions are $3,4,5,6$.

If $a<b$ and $c<d$: $a+c<b+c$ by adding $c$ to both sides of the first, and $b+c<b+d$ by adding $b$ to both sides of the second, after swapping. So $a+c<b+d$ by the chain rule. For products, $ac\le bc$: they are equal if $c=0$, and if not then multiplying $a<b$ by $c$ keeps order. Also $b$ is not 0, because $b>a\ge0$, so multiplying $c<d$ by $b$ gives $bc<bd$. Therefore $ac\le bc<bd$, and $ac<bd$.

If $a<b$, apply the product rule with $c=a$ and $d=b$ to get $a^2<b^2$. Conversely, suppose $a^2<b^2$. If $a<b$ failed, then $b\le a$, so $b^2\le a^2$ (equal if $b=a$, and by the product rule if $b<a$), and that contradicts $a^2<b^2$. So $a<b$.
:::
:::taught
An inequality can be proved by the same steps that prove an equation, provided each step has a rule that keeps order.
:::
:::
