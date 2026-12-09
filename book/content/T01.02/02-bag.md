---
title: The closed bag
---

If you solved the last problem, you handled a bag without opening it and learned everything from what was done around it. Here is the same trick on a bag of your own. Before you press anything, decide what the last picture will show, whatever number you put inside.

:::widget bag n=7
Put in 0 and then 60. The pictures are the same, because they show the steps and the steps do not change.
:::

A bag takes room to draw. A {term: letter} is a bag: write $a$ for whatever is in it, and the table after each step reads

$$a\;\longrightarrow\;2a\;\longrightarrow\;2a+10\;\longrightarrow\;a+5\;\longrightarrow\;5.$$

Here $2a$ means $2\times a$, two bags, and halving $2a+10$ gives $a+5$ because $2\times(a+5)$ is $2a+10$. Each term of the chain is an {term: expression}: a recipe that yields a number as soon as someone opens the bag. The number it yields is its {term: value}, and the value of $a+5$ is 12 when $a$ is 7. The blanks of the last chapter, :circle: :square: :triangle:, were letters before they had names, and they obey the same rule. A letter is the same number wherever it recurs. Two different letters may name different numbers or the same one, so in $a+b$ the bag $b$ is allowed to hold what $a$ holds.

A letter plays one of three parts, and a page should say which. In the trick $a$ is a {term: variable}, a number that anyone may choose, and the claim is about every choice. When a puzzle hides a number and asks for it, the letter is an {term: unknown}: the cows in a farmyard are one. And the 10 of the trick could have been any even number $k$, fixed by the performer for one performance and changed for the next, so that the trick would end at half of $k$. A letter held fixed within a discussion, though not once and for all, is a {term: parameter}.

Letters side by side multiply: $ab$ is $a\times b$, $a^2$ is $a\times a$, $a^3$ is $a\times a\times a$, and $a^n$ is a product of $n$ factors $a$, so that $a^2\cdot a^3=a^5$ by counting factors. Digits side by side mean place value instead, which is why $23$ is not $2\times3$ although $2a$ is $2\times a$. With letters the laws of the last chapter can be written once and for all:

:::law "the laws, with letters"
$$\begin{array}{ll}a+b=b+a & ab=ba\\(a+b)+c=a+(b+c) & (ab)c=a(bc)\\a(b+c)=ab+ac & a+0=a,\quad a\cdot1=a\end{array}$$

and if $a+c=b+c$ then $a=b$.
:::

Each of these was proved for all numbers at once, by a reason that never saw the numbers, and the rest of the chapter is built from them.

With numbers inside, a product of two brackets is a calculation: $(3+4)(5+6)$ is $7\times11$. With letters inside, $a+b$ is already as short as it will go, and the product cannot be carried out. Yet it must equal something that the laws can reach.

:::try P2
**Before you turn the page.** Prove that $(a+b)(c+d)=ac+ad+bc+bd$ twice: once from the laws alone, naming the law used at each step, and once by drawing a rectangle with sides $a+b$ and $c+d$ and counting its area in two ways. Then expand $(a+b)^2$ and $(a+b+c)^2$.

:::hint
Give $a+b$ a single name for a moment, as if it were one closed bag, and apply the distributive law to it.
:::
:::hint
The first use of the law produces two terms, each with $a+b$ multiplied by a single letter. Apply the law again to each. The law is written with the bracket on the right, so use the swap law to turn $(a+b)c$ round.
:::
:::hint
For the rectangle, draw a vertical line at distance $a$ from the left and a horizontal line at distance $c$ from the top. Name each of the four rooms by its two sides.
:::
:::solution
Write $X$ for $a+b$. Then $X(c+d)=Xc+Xd$ by the distributive law. Next $Xc=c(a+b)=ca+cb=ac+bc$, using the swap law, the distributive law, and the swap law twice more; likewise $Xd=ad+bd$. Together, $(a+b)(c+d)=ac+bc+ad+bd$.

For the rectangle, count the area as a whole: $a+b$ across and $c+d$ down, so $(a+b)(c+d)$. Count it again by rooms: $a$ across by $c$ down is $ac$, $b$ by $c$ is $bc$, $a$ by $d$ is $ad$, and $b$ by $d$ is $bd$.

For the square, put $c=a$ and $d=b$: $(a+b)^2=a^2+ab+ba+b^2=a^2+2ab+b^2$. For three letters, treat $a+b$ as one letter: $(a+b+c)^2=(a+b)^2+2(a+b)c+c^2=a^2+b^2+c^2+2ab+2ac+2bc$.
:::
:::taught
A rule written with letters may be used with a whole sum standing where a letter stood.
:::
:::
