---
title: Two honest questions
---

:::gate
If you can answer these five without help, skip to the next chapter.

1. Prove from the laws that $(-2)(-3)=6$.
2. Solve $|3x-1|<5$ and draw the answer.
3. Why is $\frac ab+\frac cd=\frac{ad+bc}{bd}$ forced, and what must be checked for it to be a legitimate rule?
4. Write $0.\overline{142857}$ as a fraction, and $\frac5{12}$ as a decimal.
5. Why can no number system obeying the laws contain a solution of $0\cdot x=1$?

:::answers
1. Expand $(-2)(3+(-3))=0$ by the distributive law: $(-2)(3)+(-2)(-3)=0$. Since $(-2)(3)=-6$, the number $(-2)(-3)$ is the one that cancels $-6$, which is $6$.
2. $-5<3x-1<5$ gives $-\frac43<x<2$: the numbers within $\frac53$ of $\frac13$, the two ends left out.
3. If $bx=a$ and $dy=c$, then $bd(x+y)=d(bx)+b(dy)=ad+bc$. What must be checked is that replacing a fraction by an equal one never changes the sum.
4. $\frac17$, because $10^6x-x=142857$ and $142857\times7=999999$. And $\frac5{12}=0.41\overline6$.
5. In any such system $0\cdot x=0$ for every $x$, so $0\cdot x=1$ would force $1=0$, and then every number equals $0$.
:::
:::

Somebody wants to know two things.

The first is a shepherd's. She owes her neighbor five sheep and has three in the fold. What is she worth? Call the answer $x$. What she is worth, together with the five she must hand over, is what she holds, so $x+5=3$.

The second belongs to three villagers who have seven loaves and no wish to quarrel. What does each receive? Call it $x$; three of them take seven, so $3x=7$.

Both are honest questions, and neither has an answer among the numbers you know. Add five to a whole number and you have at least five, so $x+5=3$ cannot be met. And $3\times2=6$ is too small while $3\times3=9$ is too large, so an answer to $3x=7$ would have to sit in the gap between 2 and 3, where no whole number lives.

For a long time the first question was refused outright. Diophantus, in the third century, came upon an equation of this kind, $4x+20=4$, and called it absurd. Cardano, in the sixteenth, wrote such answers down and called them fictitious. Refusal is a coherent policy: no heap of pebbles is smaller than the empty bag, so there is nothing to be worth less than nothing.

The other policy is to enlarge the world, adding new numbers until the equation has an answer. A new number is not a gift, though. Everything you have done with numbers, from column sums to solving equations, was justified by the laws of arithmetic. Numbers that disobeyed the laws would answer our two questions and leave us unable to compute with the answers. So we make one demand, and the rest of the chapter is the story of what it costs: the laws must survive.

Take the shepherd first. For each whole number $n$, adjoin a new number, written $-n$, with $n+(-n)=0$. It is the debt that cancels $n$ sheep. Does $-2$ answer her? Write 5 as $2+3$. Then $(-2)+5=(-2)+(2+3)=((-2)+2)+3=0+3=3$, where the middle step is the associative law. That is a law doing its job on a number that is not whole, and it is the only reason to believe the answer: $-2$ solves $x+5=3$ because the laws say so.

Adding was the easy half. Multiplying is the test, because now the laws must say something about a product of debts. Three debts of two sheep make a debt of six, so $3\times(-2)=-6$. But what is $(-1)\times(-1)$? The shepherd's world has no sentence for it. A debt of one sheep, taken minus one times: what could that mean? Two answers suggest themselves. One is $-1$, which keeps debts looking like debts. The other is $1$, which says that two minuses make a plus. Nobody can consult the sheep, so we must decide by the only authority we have given ourselves.

:::try P2
**Try to settle it.** Suppose the new numbers obey the laws, and that every number $x$ has an opposite $-x$ with $x+(-x)=0$. Guess first: what is $(-1)(-1)$? Then prove, naming the law you use at each step, that $a\cdot0=0$, that $(-a)b=-(ab)$, and that $(-a)(-b)=ab$, for all numbers $a$ and $b$.

:::hint
Where does the number 0 appear among the laws, and where do addition and multiplication meet?
:::
:::hint
Write $0=0+0$ inside a product. For the other two, show that $(-a)b$ and $ab$ add to 0, and that only one number adds to $ab$ to give 0.
:::
:::hint
First: $a\cdot0=a\cdot(0+0)=a\cdot0+a\cdot0$; now add the opposite of $a\cdot0$ to both sides. Second: $(-a)b+ab=((-a)+a)b$. Third: $(-a)(-b)+(-a)b=(-a)\bigl((-b)+b\bigr)$.
:::
:::solution
Only one number can be the opposite of $x$. If $x+y=0$, then $y=y+0=y+(x+(-x))=(y+x)+(-x)=0+(-x)=-x$, by the identity, associative and commutative laws.

First, $a\cdot0=a\cdot(0+0)=a\cdot0+a\cdot0$, by the identity law and the distributive law. Add $-(a\cdot0)$ to both sides and regroup (associative law): $0=a\cdot0$.

Second, $(-a)b+ab=((-a)+a)b=0\cdot b=0$, by the distributive law, the definition of $-a$, and the first part with the commutative law. So $(-a)b$ is a number that adds to $ab$ to give 0, and by the uniqueness just shown, $(-a)b=-(ab)$.

Third, $(-a)(-b)+(-a)b=(-a)\bigl((-b)+b\bigr)=(-a)\cdot0=0$, so $(-a)(-b)$ is the opposite of $(-a)b$, which is $-(ab)$ by the second part. And the opposite of $-(ab)$ is $ab$, because $ab$ adds to $-(ab)$ to give 0 and the opposite is unique. Hence $(-a)(-b)=ab$.

With $a=b=1$ this gives $(-1)(-1)=1\cdot1=1$.
:::
:::taught
Each sign rule follows from the distributive law and from the fact that anything times 0 is 0.
:::
:::
